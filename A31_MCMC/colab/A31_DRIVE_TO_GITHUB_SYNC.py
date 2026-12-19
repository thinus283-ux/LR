#!/usr/bin/env python3
"""One-time read-only Google Drive to GitHub source archive sync for DQG A31."""
import os, re, json, time, shutil, hashlib, zipfile, subprocess
from pathlib import Path
from datetime import datetime, timezone
from getpass import getpass
from google.colab import drive

REPO_URL = "https://github.com/thinus283-ux/LR.git"
BRANCH = "main"
MAX_FILES = 50000
MAX_DEPTH = 8
PROGRESS_EVERY = 200
MAX_FILE_BYTES = 1_900_000_000
MAX_ZIP_MEMBER = 500_000_000
MAX_ZIP_TOTAL = 3_000_000_000
LFS_THRESHOLD = 40 * 1024 * 1024
TEXT = {".py",".ipynb",".yaml",".yml",".json",".toml",".ini",".cfg",".md",".txt",".csv",".dat",".sh"}
BINARY = {".npz",".npy",".h5",".hdf5",".mat",".bin",".pkl",".pickle",".pt",".pth",".parquet",".db",".sqlite",".tfrecord"}
ALLOWED = TEXT | BINARY
FOLDER_TERMS = ("dqg","pqct","a31","r3","r27","dark_quantum","dark quantum","colab notebooks")
TERMS = ("dqg","pqct","a31","r3","r27","six_species","six species","glueball",
         "amplitude","amp_grid","matrix_element","matrix element","m2","elastic",
         "collision","transport","yukawa","scattering","kernel","vertex",
         "phase_space","distribution","omega_d","mchi_gev","zeta","gd_mchi",
         "camb","cobaya","bbn","cmb","lensing","matter_power","ppn","solar_system","acoustic")
SKIP = {".trash",".ipynb_checkpoints","node_modules",".cache",".venv","venv",
        "__pycache__","site-packages",".git"}
SECRET_RE = re.compile(r"(^|[._-])(secret|credential|token|password|oauth|private_key)([._-]|$)", re.I)

def has_term(s):
    low = str(s).lower()
    return any(t in low for t in TERMS)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def digest_file(path):
    h=hashlib.sha256()
    with open(path,"rb") as handle:
        for block in iter(lambda:handle.read(1024*1024),b""):
            h.update(block)
    return h.hexdigest()

def run(cmd, cwd=None, env=None):
    print("$", " ".join(map(str,cmd)), flush=True)
    subprocess.run(list(map(str,cmd)), cwd=cwd, env=env, check=True)

def category(path, suffix):
    low = path.lower()
    if any(t in low for t in ("amplitude","amp_grid","matrix_element","m2")):
        return "six_species_amplitudes_matrix_elements"
    if any(t in low for t in ("elastic","yukawa","scattering")):
        return "elastic_yukawa_scattering"
    if any(t in low for t in ("collision","kernel","vertex")):
        return "collision_kernels_vertices"
    if any(t in low for t in ("transport","21pair")):
        return "a31_transport"
    if suffix in BINARY or any(t in low for t in ("six_species","phase_space","distribution")):
        return "six_species_phase_space_arrays"
    if suffix in (".yaml",".yml"):
        return "cobaya_yaml"
    if suffix in (".py",".ipynb"):
        return "theory_colab_source"
    if any(t in low for t in ("ppn","solar_system")):
        return "ppn_solar_system"
    if any(t in low for t in ("camb","bbn","cmb","lensing","matter_power","acoustic")):
        return "cosmology_observables"
    return "source_metadata"

def main():
    print("[1/6] Mount Drive", flush=True)
    drive.mount("/content/drive", force_remount=False)
    root = Path("/content/drive/MyDrive")
    if not root.is_dir():
        raise FileNotFoundError("Google Drive did not mount.")

    print("[2/6] Get GitHub token", flush=True)
    token = None
    try:
        from google.colab import userdata
        token = userdata.get("GITHUB_TOKEN")
    except Exception:
        pass
    if not token:
        # Mobile-friendly masked token dialog with an explicit Submit button.
        # This avoids relying on an Android keyboard Enter/Done key.
        from google.colab import output
        token = output.eval_js("""
        new Promise((resolve) => {
          const overlay = document.createElement('div');
          overlay.style.cssText = 'position:fixed;inset:0;z-index:999999;background:rgba(0,0,0,.65);display:flex;align-items:center;justify-content:center;padding:18px;';
          const panel = document.createElement('div');
          panel.style.cssText = 'background:#fff;color:#111;border-radius:14px;padding:20px;width:min(440px,94vw);font:16px Arial,sans-serif;box-shadow:0 8px 35px rgba(0,0,0,.35);';
          const title = document.createElement('div');
          title.textContent = 'GitHub upload token';
          title.style.cssText = 'font-size:18px;font-weight:700;margin-bottom:10px;';
          const note = document.createElement('div');
          note.textContent = 'Paste your repository-scoped token below. It stays masked. Do not paste it into ChatGPT.';
          note.style.cssText = 'font-size:13px;line-height:1.4;margin-bottom:12px;';
          const field = document.createElement('input');
          field.type = 'password';
          field.autocomplete = 'off';
          field.spellcheck = false;
          field.placeholder = 'Paste GitHub token';
          field.style.cssText = 'box-sizing:border-box;width:100%;padding:13px;border:1px solid #888;border-radius:8px;font-size:16px;margin-bottom:14px;';
          const actions = document.createElement('div');
          actions.style.cssText = 'display:flex;gap:10px;justify-content:flex-end;';
          const cancel = document.createElement('button');
          cancel.textContent = 'Cancel';
          cancel.style.cssText = 'padding:11px 16px;border:1px solid #888;border-radius:8px;background:#fff;color:#111;font-size:15px;';
          const submit = document.createElement('button');
          submit.textContent = 'Submit token';
          submit.style.cssText = 'padding:11px 16px;border:0;border-radius:8px;background:#1967d2;color:#fff;font-weight:700;font-size:15px;';
          const finish = (value) => { overlay.remove(); resolve(value); };
          cancel.onclick = () => finish(null);
          submit.onclick = () => {
            const value = field.value.trim();
            if (!value) { field.focus(); return; }
            finish(value);
          };
          actions.append(cancel, submit);
          panel.append(title, note, field, actions);
          overlay.append(panel);
          document.body.append(overlay);
          field.focus();
        })
        """)
        token = (token or "").strip()
    if not token:
        raise RuntimeError("GitHub write token was not submitted.")

    work = Path("/content/DQG13_A31_GITHUB_SYNC")
    if work.exists():
        shutil.rmtree(work)
    work.mkdir()
    repo = work / "LR"
    print("[3/7] Install Git LFS and clone GitHub branch", flush=True)
    run(["apt-get","update","-qq"])
    run(["apt-get","install","-y","-qq","git-lfs"])
    run(["git","lfs","install"])
    run(["git","clone","--depth","1","--branch",BRANCH,REPO_URL,repo])
    run(["git","lfs","install"],cwd=repo)
    archive = repo / "A31_MCMC" / "source_archive" / "drive_material"
    archive.mkdir(parents=True, exist_ok=True)

    roots = []
    explicit = ["DQG_A31_R27_21PAIR_EFFECTIVE_YUKAWA",
                "DQG_A31_R27_CANONICAL_TRANSPORT",
                "DQG13_R3_IndependentEntropy_v2","DQG_R4",
                "DQG_APEX_R4_MCMC","Colab Notebooks"]
    for name in explicit:
        p = root / name
        if p.is_dir():
            roots.append(p)
    for p in root.iterdir():
        if p.is_dir() and any(t in p.name.lower() for t in FOLDER_TERMS):
            roots.append(p)
    roots = sorted(
        set(p.resolve() for p in roots),
        key=lambda p: (p.name.lower() == "colab notebooks", str(p).lower())
    )
    root_files = [p for p in root.iterdir()
                  if p.is_file() and p.suffix.lower() in ALLOWED | {".zip"}
                  and has_term(p.name) and not SECRET_RE.search(p.name)]
    if not roots and not root_files:
        raise RuntimeError("No DQG/A31/R27 source locations found.")

    records, seen = [], set()
    scanned = 0
    zip_members = 0
    started = time.time()

    def save(data, rel, source):
        suffix = Path(rel).suffix.lower()
        if suffix not in ALLOWED:
            return
        if len(data) > MAX_FILE_BYTES:
            records.append({"source":source,"relative_path":rel,"bytes":len(data),"status":"over_github_file_limit"})
            return
        if any(SECRET_RE.search(part) for part in Path(rel).parts):
            return
        clean = []
        for part in Path(rel).parts:
            q = re.sub(r"[^A-Za-z0-9._()+ -]","_",part).strip(" .")
            clean.append((q or "_")[:140])
        dest = archive.joinpath(*clean)
        dest.parent.mkdir(parents=True, exist_ok=True)
        sha = digest(data)
        if dest.exists() and hashlib.sha256(dest.read_bytes()).hexdigest() == sha:
            records.append({
                "source":source,
                "relative_path":str(dest.relative_to(archive.parent)),
                "bytes":len(data),
                "sha256":sha,
                "category":category(rel,suffix),
                "status":"already_archived"
            })
            return
        if dest.exists():
            dest = dest.with_name(dest.stem + "__" + sha[:10] + dest.suffix)
        dest.write_bytes(data)
        records.append({"source":source,"relative_path":str(dest.relative_to(archive.parent)),
                        "bytes":len(data),"sha256":sha,"category":category(rel,suffix),"status":"copied"})

    def inspect_zip(p, rel):
        nonlocal zip_members
        total = 0
        try:
            with zipfile.ZipFile(p,"r") as z:
                members = z.infolist()
                print(
                    f"  Inspecting ZIP {p.name}: {len(members):,} members",
                    flush=True
                )
                for member_index, m in enumerate(members, start=1):
                    if member_index % 100 == 0:
                        print(
                            f"    ZIP progress: {member_index:,}/{len(members):,} members; "
                            f"{zip_members:,} relevant members read",
                            flush=True
                        )
                    if m.is_dir():
                        continue
                    if m.file_size > MAX_ZIP_MEMBER:
                        records.append({"source":str(p),"archive_member":m.filename,
                                        "bytes":m.file_size,"status":"zip_member_over_size_limit"})
                        continue
                    suf = Path(m.filename).suffix.lower()
                    if suf not in ALLOWED:
                        continue
                    if any(SECRET_RE.search(x) for x in Path(m.filename).parts):
                        continue
                    total += m.file_size
                    if total > MAX_ZIP_TOTAL:
                        break
                    if m.file_size >= 10 * 1024 * 1024:
                        print(
                            f"    Reading relevant archive member: {m.filename} "
                            f"({m.file_size:,} bytes)",
                            flush=True
                        )
                    data = z.read(m)
                    zip_members += 1
                    text_hit = suf in TEXT and has_term(data.decode("utf-8",errors="replace"))
                    if has_term(m.filename) or text_hit or suf in BINARY:
                        save(data, Path("_zip_sources") / rel / m.filename, str(p)+"::"+m.filename)
        except Exception as e:
            records.append({"source":str(p),"status":"zip_error","error":str(e)})

    def visit(p, project_root=None):
        nonlocal scanned
        p = p.resolve()
        if p in seen or not p.is_file():
            return
        seen.add(p)
        scanned += 1
        if scanned > MAX_FILES:
            raise RuntimeError(
                f"MAX_FILES={MAX_FILES:,} reached. "
                "Narrow the selected DQG Drive folders and rerun the source-transfer utility."
            )
        if scanned % PROGRESS_EVERY == 0:
            copied_now = sum(
                x.get("status") in ("copied", "already_archived")
                for x in records
            )
            print(
                f"  scan progress: {scanned:,} files visited; "
                f"{copied_now:,} source files selected; "
                f"{zip_members:,} ZIP members inspected",
                flush=True
            )

        rel = p.relative_to(root).as_posix()
        inner_rel = (
            p.relative_to(project_root).as_posix()
            if project_root is not None else p.name
        )
        is_colab_notebooks = (
            project_root is not None
            and project_root.name.lower() == "colab notebooks"
        )
        is_named_dqg_root = project_root is not None and not is_colab_notebooks
        path_hit = has_term(inner_rel) or has_term(p.name)

        if any(SECRET_RE.search(x) for x in Path(rel).parts):
            return

        suf = p.suffix.lower()

        # The broad Colab Notebooks directory is searched by filename/path
        # only. Its unrelated notebooks are never opened or copied.
        if is_colab_notebooks and not path_hit:
            return

        if suf == ".zip":
            # DQG project archives can have generic ZIP filenames.
            # ZIP inspection is limited to named project folders.
            if path_hit or (
                project_root is not None and not is_colab_notebooks
            ):
                inspect_zip(p, rel)
            return

        if suf not in ALLOWED:
            return

        # Never archive chain samples; preserve only their configs/source files.
        if "chains" in [x.lower() for x in p.parts] and suf not in (
            ".yaml", ".yml", ".py", ".ipynb", ".json"
        ):
            return

        size = p.stat().st_size
        if size > MAX_FILE_BYTES:
            records.append({
                "source": str(p),
                "bytes": size,
                "status": "over_github_file_limit"
            })
            return

        # Binary production inputs are selected by their actual filename/path,
        # not merely because they happened to sit inside a broadly named folder.
        if suf in BINARY and not path_hit and not is_named_dqg_root:
            return

        if path_hit:
            data = p.read_bytes()
        else:
            # For text/source files, inspect a bounded prefix for DQG terms.
            # This avoids loading very large unrelated notebook/data files.
            sample_limit = 256 * 1024 if suf in (
                ".csv", ".dat", ".txt"
            ) else 2 * 1024 * 1024
            with p.open("rb") as handle:
                sample = handle.read(sample_limit)
            if not has_term(sample.decode("utf-8", errors="replace")):
                return
            data = p.read_bytes()

        save(data, rel, str(p))

    print("[4/7] Archive project source and numerical inputs",flush=True)
    for p in root_files:
        visit(p,None)
    for base in roots:
        print(" Folder:",base,flush=True)
        base_depth = len(base.parts)
        for current, dirs, files in os.walk(base):
            cp = Path(current)
            depth = len(cp.parts)-base_depth
            dirs[:] = [d for d in dirs if d.lower() not in SKIP and not d.startswith(".")]
            if depth >= MAX_DEPTH:
                dirs[:] = []
            for fn in files:
                visit(cp/fn,base)
        selected_here = sum(
            x.get("status") in ("copied", "already_archived")
            for x in records
        )
        print(
            f"  Finished folder {base.name}: "
            f"{selected_here:,} files selected so far; "
            f"{scanned:,} files visited",
            flush=True
        )

    copied = [r for r in records if r.get("status")=="copied"]
    manifest = {
        "created_utc":datetime.now(timezone.utc).isoformat(),
        "branch":BRANCH,
        "drive_roots":[str(x) for x in roots],
        "files_scanned":scanned,
        "zip_members_inspected":zip_members,
        "copied_files":len(copied),
        "copied_bytes":sum(x["bytes"] for x in copied),
        "categories":{},
        "production_integration_complete":False,
        "note":"Raw source archive only. Physical amplitudes, phase-space arrays and cosmology code must be inspected and wired into the production Cobaya/CAMB theory before MCMC is enabled.",
        "records":records
    }
    for x in copied:
        c=x.get("category","other")
        manifest["categories"][c]=manifest["categories"].get(c,0)+1

    # Preserve the canonical DQG release metadata while adding the Drive transfer record.
    manifest_path = repo/"A31_MCMC"/"source_archive"/"SOURCE_ARCHIVE_MANIFEST.json"
    if manifest_path.is_file():
        existing = json.loads(manifest_path.read_text(encoding="utf-8"))
    else:
        existing = {}
    existing["drive_sync"] = manifest
    existing.setdefault("production_integration_complete", False)
    existing.setdefault("canonical_source_fed_abundance", {
        "Omega_D_h2": 0.1149967320,
        "sampled": False,
        "purpose": "single fixed cosmological abundance"
    })
    existing.setdefault("r3_diagnostics", {
        "role": "A44 effective kinetic-equilibrium diagnostics",
        "physical_source_fed_spectrum": False,
        "branches": ["v1", "v2", "v3"],
        "averaged": False,
        "rescaled": False
    })
    manifest = existing
    manifest_path.write_text(
        json.dumps(manifest,indent=2,ensure_ascii=False),encoding="utf-8")

    archive_readme = repo/"A31_MCMC"/"source_archive"/"README.md"
    if not archive_readme.exists():
        archive_readme.write_text(
            "# A31 source archive\\n\\n"
            "Drive source and six-species inputs copied read-only by the Colab sync notebook. "
            "See SOURCE_ARCHIVE_MANIFEST.json for original paths, SHA-256 hashes and categories. "
            "Production integration remains fail-closed until the physical source inputs and "
            "source-fed Einstein-Boltzmann implementation are connected and tested.\\n",
            encoding="utf-8")

    print("[5/7] Configure Git LFS for large physical data files",flush=True)
    lfs_files=[]
    for f in archive.rglob("*"):
        if f.is_file() and f.stat().st_size >= LFS_THRESHOLD:
            relative=f.relative_to(repo).as_posix()
            run(["git","lfs","track",relative],cwd=repo)
            lfs_files.append({"path":relative,"bytes":f.stat().st_size,"sha256":digest_file(f)})
    manifest["drive_sync"]["git_lfs_files"]=lfs_files
    manifest["drive_sync"]["git_lfs_threshold_bytes"]=LFS_THRESHOLD
    (repo/"A31_MCMC"/"source_archive"/"SOURCE_ARCHIVE_MANIFEST.json").write_text(
        json.dumps(manifest,indent=2,ensure_ascii=False),encoding="utf-8")
    if len(lfs_files):
        print("Large data files set for Git LFS:",len(lfs_files))
    print("[6/7] Commit archive",flush=True)
    run(["git","config","user.name","DQG A31 Source Archive"],cwd=repo)
    run(["git","config","user.email","dqg-a31-archive@users.noreply.github.com"],cwd=repo)
    run(["git","add","A31_MCMC/source_archive",".gitattributes"],cwd=repo)
    chk=subprocess.run(["git","diff","--cached","--quiet"],cwd=repo,check=False)
    if chk.returncode != 0:
        run(["git","commit","-m","Archive DQG A31 six-species and source inputs"],cwd=repo)
    else:
        print("No new archive changes.")

    askpass=work/"askpass.sh"
    askpass.write_text("#!/bin/sh\ncase \"$1\" in *Username*) echo x-access-token ;; *) echo \"$GITHUB_TOKEN\" ;; esac\n")
    askpass.chmod(0o700)
    env=os.environ.copy()
    env["GITHUB_TOKEN"]=token
    env["GIT_ASKPASS"]=str(askpass)
    env["GIT_TERMINAL_PROMPT"]="0"
    print("[7/7] Push to GitHub",flush=True)
    run(["git","push","origin",BRANCH],cwd=repo,env=env)
    try: askpass.unlink()
    except Exception: pass
    token=None
    print("\nSYNC COMPLETE")
    print("Files uploaded:",len(copied))
    print("Large files stored through Git LFS:",len(lfs_files))
    print("Categories:",json.dumps(manifest["drive_sync"]["categories"],indent=2))
    print("Manifest: A31_MCMC/source_archive/SOURCE_ARCHIVE_MANIFEST.json")
    print("No MCMC launched; existing chains untouched.")
    print("Elapsed seconds:",round(time.time()-started,1))

if __name__ == "__main__":
    main()
