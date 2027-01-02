Before continuing, apply the Cross-Platform Governance preset:

- plan paired Bash + PowerShell script work as a single unit
- plan the man-page, the bilingual PowerShell help block, and the
  `Verb-Noun` Cmdlet alongside the script
- plan manual verification on at least one target OS per variant
- plan implementation discipline checks (Bash quoting, `set -euo
  pipefail`, `Set-StrictMode -Version Latest`, `-NoProfile`) and the
  parity-checklist artefact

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

- Ensure this plan wrapper requires concrete Markdown evidence/checklist updates for every applicable checkpoint.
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
