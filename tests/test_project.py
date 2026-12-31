import os, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from core import store
from web.app import create_app

class ProjectTest(unittest.TestCase):
    def test_shared_rules_and_web(self):
        os.environ.pop("ANTHROPIC_API_KEY", None)
        with tempfile.TemporaryDirectory() as tmp:
            store.DB, store.CSV = Path(tmp) / "t.db", Path(tmp) / "t.csv"
            store.CSV.write_text("ID,Task,Subject,Deadline,Status\n1,Old,Maths,2000-01-01,Pending\n")
            c = create_app().test_client()
            self.assertEqual(len(store.select("overdue")), 1)
            self.assertEqual(c.put("/api/tasks/1", json={"task_name": "New", "subject": "Maths"}).status_code, 200)
            self.assertEqual(store.list_tasks()[0]["task_name"], "New")
            self.assertEqual(c.post("/api/tasks", json={}).status_code, 400)
            self.assertEqual(c.post("/api/deadlines", json={"task_name": "new", "subject": "maths", "deadline": "bad"}).status_code, 400)
            self.assertIn("New", c.post("/api/ai", json={}).json["answer"])
            self.assertEqual(c.delete("/api/tasks/1").status_code, 200)
            create_app()  # a restart must not re-import the CSV
            self.assertEqual(store.list_tasks(), [])

if __name__ == "__main__":
    unittest.main()
