"""report_text.py - fill the report from facts, without pasting secrets."""
def report(ecosystem, name, versions, observed):
    return (f"Ecosystem: {ecosystem}\nPackage: {name}\nVersions: {', '.join(versions)}\n"
            f"Observed: {observed}\n")

if __name__ == "__main__":
    print(report("npm", "fastfmt-utils", ["1.0.0"], "postinstall reads ~/.npmrc"))
