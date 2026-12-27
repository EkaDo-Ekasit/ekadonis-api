import tempfile, unittest
from pathlib import Path
from build_merge_commit_slots import append, payload, verify
def item(sha, parents):
 return {"sha":sha,"parents":[{"sha":x} for x in parents],"commit":{"tree":{"sha":"a"*40},"message":"merge","author":{"date":"2026-12-28T00:00:00Z"},"committer":{"date":"2026-12-28T00:00:01Z"}}}
class T(unittest.TestCase):
 def test_detect_merge(self):
  self.assertIsNone(payload("o/r",item("1"*40,["2"*40])))
  self.assertEqual(len(payload("o/r",item("1"*40,["2"*40,"3"*40]))["parent_shas"]),2)
 def test_append_reuse(self):
  with tempfile.TemporaryDirectory() as t:
   m=Path(t)/"m.jsonl";b=Path(t)/"m.bin";p=payload("o/r",item("1"*40,["2"*40,"3"*40]))
   self.assertEqual(append([p],m,b)["new_slots"],1)
   self.assertEqual(append([p],m,b)["new_slots"],0)
   self.assertEqual(b.stat().st_size,32);self.assertEqual(len(verify(m,b)),1)
 def test_corrupt_binary_fails(self):
  with tempfile.TemporaryDirectory() as t:
   m=Path(t)/"m.jsonl";b=Path(t)/"m.bin";p=payload("o/r",item("1"*40,["2"*40,"3"*40]))
   append([p],m,b);b.write_bytes(b"x"*32)
   with self.assertRaises(ValueError):verify(m,b)
if __name__=="__main__":unittest.main()
