# Ausführungsnachweis / Execution evidence

## Deutsch

Öffne im Projekt `.specify/presets/cross-platform-governance`.
Prüfe, ob die gewählte Startdatei und `scripts/check_execution.py` vorhanden
sind. Fehlt eine Datei, halte an und vergleiche die Installation mit dem
veröffentlichten Archiv. Starte die Datei direkt über ihren Pfad.

Starte im Ordner des installierten Presets mit Python ab 3.11. Lass die beiden
JSON-Dateien und ihre Prüfsummen getrennt bestätigen. Die Aufzeichnung muss
im Prozess erfolgen, der das Programm wirklich startet. Geheimnisse gehören
in keine der beiden Dateien.

- Der Auftrag enthält `schema` als Text `1`, `attempt` (Versuch), `platform`,
  `architecture`, `toolchain` (Werkzeugversion), `source` (Quellstand),
  `compiler` (geordnete Optionen) und `cache` (aktive Paketablage).
- `originals` und `locks` ordnen relativen Dateinamen unter dem Stammordner
  SHA-256-Werte zu. `target` und `additional` trennen Zielpakete und weitere
  Archive unter `cache`. Leere Gruppen benötigen unter `notApplicable` jeweils
  eine Begründung mit dem gleichen Schlüssel.
- `build`, `package` und `program` sind relative Dateien unter dem Stammordner.
  Alle drei müssen zur erwarteten Prüfsumme `sha256` passen. `args` ist die Folge
  der Argumente. `unorderedPrefix` ist normalerweise eine leere Liste. Nur
  nachweislich voneinander unabhängige Schalter am Anfang dürfen darin stehen.
- Das Laufprotokoll enthält den ersten Punkt, `program`, `sha256`, `args`,
  `exit` (Rückgabecode 0) und `origin` mit `direct` oder `reused`. Bei
  Wiederverwendung ist der ursprüngliche `reuseKey` aus Plattform, Architektur,
  Werkzeugversion, Quellstand, Compileroptionen, Prüfsumme und den geplanten
  Argumenten erforderlich. Ein Ersatztest (`substitute`) zählt getrennt und
  belegt den direkten Start nicht.

Ein vollständiges [Testbeispiel](../tests/test_execution.py) enthält beide
Strukturen. Der Prüfer vergleicht Dateien und Protokoll. Prüfe vor dem Neubau
die Originale separat, damit der Neubau keinen Verlust überdeckt.

## English

Run the wrappers as files from `.specify/presets/cross-platform-governance` in
your project. Check that the selected wrapper and `scripts/check_execution.py`
are present before use. If missing, stop and check the package against the
release archive. No script resolution by name is needed.

Start in the installed preset folder with Python 3.11 or later. Have the two
JSON files and their digests confirmed independently. The launching process
must record actual values. Keep secrets out of both files.

- The plan contains string `schema` set to `1`, `attempt`, `platform`,
  `architecture`, `toolchain`, `source`, ordered `compiler` options and active `cache`.
- `originals` and `locks` map root-relative files to SHA-256 digests.
  `target` and `additional` separate target and extra archives inside `cache`.
  Justify each empty group under its own key in `notApplicable`.
- Root-relative `build`, `package` and `program` must match the expected `sha256`.
  `args` holds ordered arguments. Leave `unorderedPrefix` empty unless leading
  switches are proven independent.
- Record the first item plus `program`, `sha256`, `args`, `exit` (zero) and
  `origin` (`direct` or `reused`) in the run file. For reuse provide the original
  `reuseKey` with platform, architecture, toolchain, source, compiler options,
  digest and planned arguments. Count `substitute` separately. It cannot prove
  direct execution.

See the [complete fixture](../tests/test_execution.py). The validator compares
the files and record. Check originals separately before rebuilding to detect loss.
