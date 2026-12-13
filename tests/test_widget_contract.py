import unittest

from widgets.backend import make_widget


class WidgetContract(unittest.TestCase):
    def test_metrics_compile_to_native_layout(self):
        result = make_widget("metric", "Build status", {"value": 3, "unit": "checks"},
                             widget_id="build", presentation="canvas", revision=1)
        self.assertEqual((result["kind"], result["id"], result["revision"]),
                         ("view", "build", 1))
        self.assertFalse(result["floating"])
        self.assertTrue(result["data"]["layout"])

    def test_update_preserves_id(self):
        for rev in (1, 2):
            result = make_widget("progress", "Build", {"value": rev, "maximum": 2},
                                 widget_id="build", revision=rev)
            self.assertEqual((result["id"], result["data"]["value"]), ("build", rev))

    def test_executable_widget_content_is_not_accepted(self):
        with self.assertRaises(ValueError):
            make_widget("view", "Rejected", {"layout": {"type": "script", "text": "run"}})

    def test_reserved_id_is_rejected(self):
        with self.assertRaises(ValueError):
            make_widget("text", "Rejected", {"text": "hello"}, widget_id="jarvis_tasks")
