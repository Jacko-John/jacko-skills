"""Verify MathJax SVG rendering on Canvas, error detection, and fast-canvas compositing."""
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from browser_runtime import launch_chromium
import video_engine as engine


class MathJaxCanvasTests(unittest.TestCase):
    def _timeline(self, scene_id: str, n_beats: int = 1):
        return [
            dict(
                scene_idx=0, scene_id=scene_id, global_idx=i, beat_idx=i, sub="",
                cue={"step": i}, marks={}, start_sec=float(i), step_start_sec=float(i),
                speech_end_sec=i + 0.8, end_sec=i + 1.0, continuous=True,
                anim_settle_sec=engine.DOM_ENTER_SEC,
            )
            for i in range(n_beats)
        ]

    def test_mathjax_svg_renders_on_canvas_and_keeps_fast_compositor(self):
        scene = engine.Scene(
            scene_id="math_stage",
            section_label="Math",
            clean_stage=True,
            html='<canvas class="mg-stage" id="c" width="1920" height="1080"></canvas>',
            beats=[engine.Beat("formula", continuous=True)],
            js_frame=r"""
            const canvas = ctx.sceneEl.querySelector("#c");
            const c = canvas.getContext("2d");
            mgClear(c);
            mgFormula(c, 960, 320, "\\frac{\\partial L}{\\partial \\theta} = \\sum_{i=1}^{N} x_i", { size: 36 });
            mgMath(c, 960, 520, "\\lambda = " + (0.5 + ctx.p).toFixed(2), { color: "#2563eb", size: 30 });
            mgPill(c, 960, 680, "门槛 $\\lambda = 0.5$ 与 $y > 0$", { fg: "#1e40af" });
            """,
        )
        ep = engine.Episode("01", "Math", "", "math.mp4", [scene])
        timeline = self._timeline("math_stage")

        with TemporaryDirectory() as work, sync_playwright() as pw:
            html_path = Path(work) / "episode.html"
            engine.build_episode_html(ep, str(html_path), timeline=timeline)
            browser = launch_chromium(pw)
            page = browser.new_page(viewport={"width": 1920, "height": 1080})
            page.goto(html_path.as_uri(), wait_until="load")
            page.evaluate("() => window.__d2vReady")
            page.add_script_tag(path=str(Path(__file__).resolve().parents[1] / "scripts" / "canvas_capture.js"))

            payload = engine._build_frame_entries(timeline, 1.0, 6)[2]["payload"]
            plan_kind = page.evaluate(
                """async (frame) => {
                  const comp = createFrameCompositor();
                  const req = await comp.prepare(frame);
                  return req ? req.kind : null;
                }""",
                payload,
            )
            # First frame on a fast canvas scene should request a cached backdrop plate, not a full-page fallback.
            self.assertEqual(plan_kind, "plate")

            # Verify non-empty painted ink inside each of the three MathJax SVG regions on the canvas.
            ink_counts = page.evaluate(
                """() => {
                  const c = document.getElementById("c").getContext("2d");
                  const countInk = (x, y, w, h) => {
                    const d = c.getImageData(x, y, w, h).data;
                    let n = 0;
                    for (let i = 3; i < d.length; i += 4) if (d[i] > 20) n++;
                    return n;
                  };
                  return {
                    formula: countInk(700, 240, 520, 160),
                    dynamicMath: countInk(820, 480, 280, 80),
                    pill: countInk(740, 640, 440, 80),
                    errors: window.__d2vMathErrors,
                  };
                }"""
            )
            self.assertEqual(ink_counts["errors"], [])
            self.assertGreater(ink_counts["formula"], 500)
            self.assertGreater(ink_counts["dynamicMath"], 200)
            self.assertGreater(ink_counts["pill"], 500)
            browser.close()

    def test_invalid_latex_is_recorded_in_math_errors(self):
        scene = engine.Scene(
            scene_id="bad_math",
            section_label="Bad",
            clean_stage=True,
            html='<canvas class="mg-stage" id="c" width="1920" height="1080"></canvas>',
            beats=[engine.Beat("bad", continuous=True)],
            js_frame=r"""
            const c = ctx.sceneEl.querySelector("#c").getContext("2d");
            mgClear(c);
            mgFormula(c, 960, 400, "\\notarealcommand{x}");
            """,
        )
        ep = engine.Episode("01", "Bad", "", "bad.mp4", [scene])
        timeline = self._timeline("bad_math")

        with TemporaryDirectory() as work, sync_playwright() as pw:
            html_path = Path(work) / "episode.html"
            engine.build_episode_html(ep, str(html_path), timeline=timeline)
            browser = launch_chromium(pw)
            page = browser.new_page(viewport={"width": 1920, "height": 1080})
            page.goto(html_path.as_uri(), wait_until="load")
            page.evaluate("() => window.__d2vReady")
            payload = engine._build_frame_entries(timeline, 1.0, 6)[0]["payload"]
            page.evaluate("window.seekToState", payload)
            errors = page.evaluate("() => window.__d2vMathErrors")
            self.assertEqual(len(errors), 1)
            self.assertIn("notarealcommand", errors[0]["tex"])
            browser.close()


if __name__ == "__main__":
    unittest.main()
