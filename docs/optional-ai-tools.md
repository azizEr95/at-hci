<!-- COURSE GUIDE (READ-ONLY): Do not modify this file during student project work. -->
# Optional Tools & AI

*(Course Guide — read-only; students do not need to edit this page.)*

<div class="ai-notice">
<p class="ai-notice-title">Important — BHT Berlin AI Guideline (<a href="https://www.bht-berlin.de/fileadmin/oe/pressestelle/amtliche_mitteilung/2026/amtliche_mitteilung_26-2026.pdf" target="_blank" rel="noopener"><em>Leitlinie für den Einsatz von Künstlicher Intelligenz in der Hochschullehre an der Berliner Hochschule für Technik (BHT)</em> — Amtliche Mitteilung Nr. 26/2026, PDF</a>)</p>
<p>Using the tools and AI described on this page is optional. You can complete and earn full credit for the entire semester project using only the core tools in <a href="technical-stack.html">Technical Stack</a>. Choosing not to use external AI or freemium services causes no disadvantage (§ 9). <strong>However, if you do use AI, documenting it in <code>AI_USAGE.md</code> is mandatory</strong> (§ 7, § 8).</p>
<p>If you choose to use AI as an optional learning or prototyping aid:</p>
<ol>
<li><strong>Prefer BHT-hosted AI systems</strong> (e.g., <em>BHT Standard (offline)</em>) over external cloud providers whenever possible (§ 9).</li>
<li><strong>External AI is voluntary</strong> and requires your own informed decision; never enter personal data (names, emails, matriculation numbers) or confidential/copyrighted materials (§ 4, § 5, § 9).</li>
<li><strong>Verify, revise, and document (mandatory)</strong> every AI-assisted contribution in <code>AI_USAGE.md</code> at the repository root (§ 7, § 8). AI output alone is not independent work (<em>keine Eigenleistung</em>).</li>
</ol>
</div>

## 1. Wokwi — Circuit Simulator (Freemium) <span style="display:inline-block;padding:1px 7px;margin-left:6px;font-size:0.72em;font-weight:600;border-radius:10px;background:#fef3c7;color:#92400e;border:1px solid #fcd34d;vertical-align:middle;">optional</span>

- **Website:** [wokwi.com](https://wokwi.com/)
- **Pricing:** Freemium — the Community plan (€0/mo) provides unlimited public simulations and Virtual WiFi for Arduino UNO, ESP32, and Raspberry Pi Pico. Paid tiers (€7–€25/mo) are not needed for this course.
- **When it helps:** Testing basic Arduino/ESP32 code logic, Serial communication, buttons, potentiometers, LEDs, and standard servos in the browser before wiring physical hardware.
- **Limitations:**
  - Free saved projects are public and require creating a Wokwi account (do not reuse your BHT Campus password).
  - Wokwi does not simulate specialized haptic actuators or physical force feedback.
- **Course rule:** Always keep your authoritative schematic in `electronics/` (KiCad `.kicad_sch`), not only in Wokwi.

## 2. ROS 2 — Robotics & Mechanism Simulation (Open Source) <span style="display:inline-block;padding:1px 7px;margin-left:6px;font-size:0.72em;font-weight:600;border-radius:10px;background:#fef3c7;color:#92400e;border:1px solid #fcd34d;vertical-align:middle;">optional</span>

- **Website:** [docs.ros.org](https://docs.ros.org/)
- **When it helps:** Strictly optional — useful only if your team is simulating robotic arms or complex multi-DoF grounded haptic mechanisms (e.g., with Gazebo and RViz2) before building hardware. For standard handheld/wearable haptic controllers, direct Serial / WebSerial between Arduino/ESP32 and Processing, p5.js, Unity, or Three.js is much simpler and recommended.
- **Installation:** Runs natively on Ubuntu Linux, or on Windows via WSL 2 (Windows Subsystem for Linux) with Ubuntu (`wsl --install -d Ubuntu`).
- **Advantages of WSL 2 on Windows:**
  1. **No dual-boot or heavy virtual machine needed:** Runs a full Ubuntu environment directly alongside your Windows tools (Arduino IDE, Autodesk Fusion, VS Code) with much lower RAM/CPU overhead.
  2. **Native GUI & seamless file access:** Supports Linux graphical simulation tools (such as RViz2 and Gazebo) out of the box via WSLg while sharing files directly with your Windows workspace.

## 3. Autodesk Fusion MCP Server (AI CAD Assistance) <span style="display:inline-block;padding:1px 7px;margin-left:6px;font-size:0.72em;font-weight:600;border-radius:10px;background:#fef3c7;color:#92400e;border:1px solid #fcd34d;vertical-align:middle;">optional</span>

- **Documentation:** [Autodesk Fusion Desktop MCP Server](https://help.autodesk.com/view/ADSKMCP/ENU/?guid=ADSKMCP_FusionDesktopMcp_autodesk_fusion_mcp_server_html)
- **Claude + Fusion overview:** [Autodesk Fusion with Claude](https://www.autodesk.com/campaigns/fusion-360/claude-fusion) (Autodesk page on connecting Claude to Fusion)
- **Strictly optional:** Autodesk Fusion is used directly without AI in this course; connecting an MCP client is completely voluntary.
- **Required 3D modelling skills (even if using AI assistance):** Every student must still be able to work independently with the Autodesk Fusion Timeline (`Edit Sketch` / `Edit Feature`), create and modify 2D sketches (sketch planes, lines, circles, rectangles, arcs, constraints, Dimension `D`, and Mirror), and apply the core 3D tools taught in the 3D Modelling lecture — including Extrude (new body, cut, *to object*), Shell, Split Body (two hollow halves), and designing wall-connected M3 threaded insert supports and counterbore screw supports.
- Any geometry created or modified with MCP assistance must be manually verified in Fusion (wall thickness, tolerances, printability), revised as needed, and transparently logged in `AI_USAGE.md`.
