"""baseline.py - a one-screen baseline for a repository."""
import pathlib

def baseline(root="."):
    r = pathlib.Path(root)
    return {"lockfile": any((r / n).exists() for n in
                            ("package-lock.json", "pnpm-lock.yaml", "uv.lock")),
            "release age set": any("min-release-age" in (r / n).read_text(errors="ignore")
                                   or "exclude-newer" in (r / n).read_text(errors="ignore")
                                   for n in (".npmrc", "pyproject.toml") if (r / n).is_file()),
            "workflows": len(list(r.glob(".github/workflows/*.y*ml")))}

if __name__ == "__main__":
    print(baseline())
