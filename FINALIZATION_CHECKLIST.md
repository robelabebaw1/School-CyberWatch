# School CyberWatch Finalization Checklist

## Verify the project

1. Open the `School-CyberWatch` folder in VS Code.
2. Press **Ctrl + `** to open the terminal.
3. Confirm that the prompt ends with `School-CyberWatch>`.
4. Run:

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```

Expected result: `Ran 15 tests` followed by `OK`.

## Run the local dashboard

Run:

```powershell
$env:PYTHONPATH = "src"
py -m school_cyberwatch dashboard
```

The dashboard opens automatically in your default browser. It is local-only
and uses bundled fictional data.

## Run the demonstration

```powershell
py -m school_cyberwatch demo
```

The demo shows fictional login alerts, a fictional integrity change, incident
timelines, risk scores, and a JSON-report preview. Temporary demo files are
removed automatically when it ends.

## Publish safely

Before publishing, verify that the repository contains no passwords, API keys,
real names, or real school data. The included `.gitignore` excludes generated
reports and Python caches. Use your school’s AI-assistance policy and describe
the system honestly as a local fictional-data prototype.
