let serialPort = null;
let writer = null;
let statusText = "Not connected";
let lastCommand = "None";

function setup() {
  createCanvas(520, 220);

  document.getElementById("connectBtn").addEventListener("click", connectSerial);
  document.getElementById("clickBtn").addEventListener("click", () => sendCommand("P,180,40"));
  document.getElementById("pulseBtn").addEventListener("click", () => sendCommand("P,255,150"));
  document.getElementById("stopBtn").addEventListener("click", () => sendCommand("X"));
}

function draw() {
  background(26, 30, 38);
  fill(240);
  textSize(15);
  text("Status: " + statusText, 20, 48);
  fill(120, 220, 160);
  text("Last command: " + lastCommand, 20, 84);
}

async function connectSerial() {
  if (!("serial" in navigator)) {
    statusText = "WebSerial not supported (use Chrome or Edge)";
    return;
  }
  try {
    serialPort = await navigator.serial.requestPort();
    await serialPort.open({ baudRate: 115200 });
    writer = serialPort.writable.getWriter();
    statusText = "Connected (115200 baud)";
  } catch (err) {
    statusText = "Connection cancelled or failed: " + err.message;
  }
}

async function sendCommand(cmd) {
  lastCommand = cmd;
  if (!writer) return;
  const data = new TextEncoder().encode(cmd + "\n");
  await writer.write(data);
}
