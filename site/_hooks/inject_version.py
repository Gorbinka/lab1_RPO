from pathlib import Path

def on_config(config, **kwargs):
    version_file = Path(__file__).parents[2] / "VERSION"
    if version_file.exists():
        config.extra["version"] = version_file.read_text().strip()
    return config