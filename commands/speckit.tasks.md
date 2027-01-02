Before continuing, apply the Cross-Platform Governance preset:

- add explicit tasks for both `*.sh` and `*.ps1` variants in the same
  change
- add tasks for the Unix man-page and the bilingual PowerShell help
  block
- add a task to expose the PowerShell variant as a Cmdlet with an
  approved `Verb-Noun` name
- add a parity-verification task using the script-parity checklist

## Start aus dem ausgelieferten Paket / Packaged startup

DE: Übernimm die Beispiele aus dem fertigen Handbuch. Starte das ausgelieferte Paket je unterstützter Umgebung mit frischem Benutzerprofil aus einem anderen Ordner, auch mit Leerzeichen im Pfad. Belege Startordner, aufgelöste Laufzeit, geladene Komponenten, Soll- und Istausgabe, Fehlerkorrektur und Beenden. Ein fehlgeschlagener Start bleibt ein Fehler.

EN: Copy examples from the final manual. In each supported environment launch the delivered package under a fresh user profile from an unrelated working directory, including a path with spaces. Record the resolved runtime, loaded components, expected and actual output, recovery and exit. Failure to start is a failure.

## Ausführungsumgebung / Execution environment

DE: Belege pro Ziel den Host oder Gast, Betriebssystem, Architektur, Shell, Arbeitsordner,
aufgelöste Build-Werkzeuge, aktive Laufzeit, tatsächliche Ausgabepfade und erforderliche
Umgebungsvariablen ohne Geheimnisse. Prüfe das erzeugte Paket aus einem frischen
Benutzerkontext. Vergleiche nach Wiederaufnahme die Bindung. Abweichungen vor Produkttests
klären und betroffene Starts wiederholen.

EN: For each target record host or guest, OS, architecture, shell, working directory,
resolved build tools, active runtime, actual output paths and required environment variables
without secrets. Launch the built package in a fresh user context. Compare bindings after
resume. Resolve drift before product testing and repeat affected launches.

{CORE_TEMPLATE}

Audit-ready evidence requirement:

- Ensure this tasks wrapper requires concrete Markdown evidence/checklist updates for every applicable checkpoint.
- If a checkpoint does not apply in the current Spec-Kit run, require `N/A` with a short rationale instead of omitting it.
- If a checkpoint is undecided, require `Open` with owner, follow-up, and re-evaluation trigger.

## Nutzungshilfe / Reader help

DE: Dieselbe fachliche Funktion auf benannten Plattformen prüfen, ohne nicht ausgeführte Tests zu behaupten. Diese Command-Erklärung ändert keine Berechtigungen oder Voraussetzungen.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-cross-platform-governance/blob/main/docs/user-guide.md).

EN: Check the same functional behaviour on named platforms without claiming unperformed tests. This command explanation changes no authority or prerequisites.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-cross-platform-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.

## Ausführungsbelege / Execution evidence

DE: Lege vor dem Bau fest, welche Originale, Paketversionen und zusätzlichen
Archive spätere Prüfungen benötigen. Prüfe sie im tatsächlich gewählten
Arbeitsordner ohne Netzwerk. Halte fehlende Werkzeuge, falsche Suchpfade und
Compilerfehler getrennt fest. Übernimm erst nach dem Test die Bauausgabe ins
Paket. Erfasse beim Start die aufgelöste Datei und die tatsächlich übergebenen
Argumente. Vergleiche sie mit dem Auftrag. Im ausgelieferten Preset ab
`scripts/` das Werkzeug `Test-ExecutionEvidence.ps1` oder
`Test-ExecutionEvidence.sh` mit fünf Argumenten verwenden. Diese sind der
gemeinsame Stammordner, der Auftrag, dessen SHA-256, das unabhängige
Laufprotokoll und dessen SHA-256. Der Prüfer liest nur und braucht Python ab
3.11. Siehe [Format und Grenzen](https://github.com/hindermath/spec-kit-preset-cross-platform-governance/blob/main/docs/execution.md).
Fehlende Pflichtbelege vor Übergabe beheben. Ein Textbeispiel beweist keinen Start.

EN: Before building, identify originals, lock files and additional archives
for later checks. Verify them offline in the selected workspace. Record tool
absence, lookup errors and compiler failures separately. Copy the build output
to the package after testing. Record the resolved file and actual arguments at
launch. Compare them against the plan. From the installed preset run
`scripts/Test-ExecutionEvidence.ps1` or `scripts/Test-ExecutionEvidence.sh`
with the evidence root, plan, plan SHA-256, independent run record and its
SHA-256. The read-only check needs Python 3.11 or later.
See [format and limits](https://github.com/hindermath/spec-kit-preset-cross-platform-governance/blob/main/docs/execution.md).
Resolve missing required evidence before handoff. A text example cannot prove execution.
