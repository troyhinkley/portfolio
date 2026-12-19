"""Keep existing public project URLs when grouping Markdown under docs/projects/."""
def on_files(files, config):
    for file in files.documentation_pages():
        if file.src_uri.startswith("projects/"):
            file.dest_uri = file.dest_uri.removeprefix("projects/")
    return files
