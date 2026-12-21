"""Keep existing public project URLs and include standalone /publications/ in MkDocs serve/build."""
from pathlib import Path
from mkdocs.structure.files import File


def on_files(files, config):
    for file in files.documentation_pages():
        if file.src_uri.startswith("projects/"):
            file.dest_uri = file.dest_uri.removeprefix("projects/")

    repo_root = Path(config["docs_dir"]).resolve().parent.parent
    pub_dir = repo_root / "publications"
    if pub_dir.is_dir():
        for src_path in sorted(pub_dir.rglob("*")):
            if src_path.is_file() and not src_path.name.startswith("."):
                rel = src_path.relative_to(repo_root).as_posix()
                files.append(
                    File(
                        path=rel,
                        src_dir=str(repo_root),
                        dest_dir=config["site_dir"],
                        use_directory_urls=config["use_directory_urls"],
                    )
                )
    return files
