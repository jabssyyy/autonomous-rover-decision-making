import json
from pathlib import Path
import tempfile
import unittest
from check_phase1 import PolicyChecks, result, marker
from loop_judges import completed


class LoopChecks(PolicyChecks):
    def test_ordered_mission_advances_only_after_confirmation(self):
        self.pol['ordered_markers'] = True
        a, _ = self.run_case(result([marker('M01', 30, .3), marker('M02', 2, 1)], assigned=['M01', 'M02']))
        self.assertEqual(a['target']['label'], 'M01')
        a, _ = self.run_case(result([marker('M02', 2, 1)], t=2, assigned=['M01', 'M02'], confirmed=['M01']))
        self.assertEqual(a['target']['label'], 'M02')

    def test_loop_requires_all_four_and_ignores_partial_write(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'observations.jsonl'
            mission = {'assigned_markers': ['M01', 'M02', 'M03', 'M04'], 'confirmed_markers': ['M04']}
            path.write_text(json.dumps({'mission': mission}) + '\n')
            self.assertFalse(completed(path))
            mission['confirmed_markers'] = mission['assigned_markers']
            path.write_text(json.dumps({'mission': mission}) + '\n{"mis')
            self.assertTrue(completed(path))


if __name__ == '__main__':
    unittest.main(verbosity=2)

