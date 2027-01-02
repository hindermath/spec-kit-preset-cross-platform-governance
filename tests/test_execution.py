"""Exercise the actual validator on synthetic archives and observed commands."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'


class Execution(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        (self.root/'cache').mkdir()
        for name in ['build', 'package', 'run', 'cache/direct', 'cache/transitive', 'lock', 'original']:
            (self.root/name).write_bytes(b'demo')
        h = hashlib.sha256(b'demo').hexdigest()
        self.plan = dict(schema='1', attempt='run-1', platform='test', architecture='arm64',
                         toolchain='compiler@1', source='revision', compiler=['-strict'], cache='cache',
                         build='build', package='package', program='run', sha256=h, originals={'original':h},
                         locks={'lock':h}, target={'direct':h}, additional={'transitive':h},
                         args=['-NoProfile','-NoLogo','-File','demo'], unorderedPrefix=['-NoProfile','-NoLogo'])
        self.run = dict(self.plan, args=['-NoLogo','-NoProfile','-File','demo'], exit=0, origin='direct')

    def validate(self, ok, runner=None):
        args = [str(self.root)]
        for name, value in [('plan',self.plan),('run-data',self.run)]:
            data = json.dumps(value).encode()
            (self.root/name).write_bytes(data)
            args.extend([str(self.root/name), hashlib.sha256(data).hexdigest()])
        result = subprocess.run([*(runner or [sys.executable,'-I','-B',str(SCRIPTS/'check_execution.py')]),
                                 *args],capture_output=True,timeout=30)
        self.assertEqual(result.returncode, 0 if ok else 1, result.stderr)
        if ok:
            self.assertEqual(json.loads(result.stdout)['attempt'], self.plan['attempt'])

    def test_wrappers(self):
        self.validate(True,['pwsh','-NoProfile','-File',str(SCRIPTS/'Test-ExecutionEvidence.ps1')])
        if os.name != 'nt':
            self.validate(True,['bash',str(SCRIPTS/'Test-ExecutionEvidence.sh')])

    def test_missing_and_stale(self):
        for name in ['build','package','run','cache/direct','cache/transitive','lock','original']:
            path = self.root/name
            path.write_bytes(b'old')
            self.validate(False)
            path.unlink()
            self.validate(False)
            path.write_bytes(b'demo')

    def test_absolute_and_traversal(self):
        with tempfile.TemporaryDirectory() as tmp:
            outside = Path(tmp).resolve() / 'original'
            outside.write_bytes(b'demo')
            for path in (str(outside), '../original', '/tmp/original', 'C:/original', '//host/share/file'):
                self.plan['originals'] = {path:self.plan['sha256']}
                self.validate(False)

    def test_contract(self):
        for key, value in [('cache','default'), ('args',['-File','-NoProfile']),('exit',1),
                           ('args',['-NoLogo','-File','demo']),('origin','substitute'),
                           ('attempt','older'), ('compiler',[]), ('program','package')]:
            old = self.run[key]
            self.run[key] = value
            self.validate(False)
            self.run[key] = old
        self.run['origin'] = 'reused'
        self.run['reuseKey'] = {k:self.plan[k] for k in (
            'platform', 'architecture', 'toolchain', 'source', 'compiler', 'sha256', 'args')}
        self.validate(True)
        self.run['reuseKey']['platform'] = 'other'
        self.validate(False)
        self.run['origin'] = 'direct'
        self.plan['unorderedPrefix'] = []
        self.validate(False)
        self.run['args'] = list(self.plan['args'])
        self.validate(True)
