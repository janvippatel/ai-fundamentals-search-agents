import unittest
import os
import shutil
from q1_spam_agent import SimpleReflexSpamAgent
from q2_search import WaterJugProblem, BREADTH_FIRST_SEARCH

class TestSpamAgent(unittest.TestCase):
    def setUp(self):
        # Setup temporary directories and files for testing
        os.makedirs("data/test_incoming", exist_ok=True)
        os.makedirs("data/test_spam", exist_ok=True)
        os.makedirs("data/test_inbox", exist_ok=True)
        
        with open("data/allow_list.txt", "w") as f: f.write("good.com\n")
        with open("data/restrict_list.txt", "w") as f: f.write("bad.com\n")
        with open("data/bad_words.txt", "w") as f: f.write("lottery\nviagra\n")

        self.agent = SimpleReflexSpamAgent("data/allow_list.txt", "data/restrict_list.txt", "data/bad_words.txt")

    def create_eml(self, filename, sender, body):
        filepath = f"data/test_incoming/{filename}"
        with open(filepath, "w") as f:
            f.write(f"From: sender@{sender}\n\n{body}")
        return filepath

    def test_restrict_list(self):
        eml = self.create_eml("1.eml", "bad.com", "Hello world.")
        action = self.agent.process_email(eml, "data/test_spam", "data/test_inbox")
        self.assertEqual(action, "spam")

    def test_allow_list_overrides_bad_words(self):
        # Over 5 bad words, but on allow list
        body = "lottery " * 6
        eml = self.create_eml("2.eml", "good.com", body)
        action = self.agent.process_email(eml, "data/test_spam", "data/test_inbox")
        self.assertEqual(action, "inbox")

    def test_bad_words_trigger(self):
        body = "lottery " * 6
        eml = self.create_eml("3.eml", "unknown.com", body)
        action = self.agent.process_email(eml, "data/test_spam", "data/test_inbox")
        self.assertEqual(action, "spam")

    def tearDown(self):
        shutil.rmtree("data/test_incoming")
        shutil.rmtree("data/test_spam")
        shutil.rmtree("data/test_inbox")


class TestSearchAlgorithm(unittest.TestCase):
    def test_water_jug_bfs(self):
        problem = WaterJugProblem()
        goal_node = BREADTH_FIRST_SEARCH(problem)
        
        self.assertNotEqual(goal_node, "failure")
        self.assertTrue(1 in goal_node.STATE)
        
        # Verify the sequence of actions actually results in the goal state
        state = (0,0,0)
        path = []
        node = goal_node
        while node.PARENT is not None:
            path.append(node.ACTION)
            node = node.PARENT
        path.reverse()
        
        for action in path:
            state = problem.RESULT(state, action)
            
        self.assertEqual(state, goal_node.STATE)

if __name__ == '__main__':
    unittest.main()