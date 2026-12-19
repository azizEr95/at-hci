/*
 * Haptic Controller — Alternative Starter Firmware (ESP32)
 * Advanced Topics in HCI — BHT Berlin
 *
 * Uses the same Serial protocol as Arduino UNO R4 (115200 baud):
 *   P,<intensity 0-255>,<duration_ms>  -> Trigger non-blocking PWM haptic pulse
 *   X                                  -> Stop actuator
 *
 * Note: ESP32 GPIO logic is 3.3V. Always drive motors/servos via an external driver/supply
 * with a shared GND.
 */

const int HAPTIC_PWM_PIN = 25;

unsigned long pulseEndMs = 0;
bool pulseActive = false;
String inputBuffer = "";

void setup() {
  Serial.begin(115200);
  pinMode(HAPTIC_PWM_PIN, OUTPUT);
  analogWrite(HAPTIC_PWM_PIN, 0);
  Serial.println("READY:HAPTIC_ESP32");
}

void loop() {
  if (pulseActive && millis() >= pulseEndMs) {
    analogWrite(HAPTIC_PWM_PIN, 0);
    pulseActive = false;
  }

  while (Serial.available() > 0) {
    char c = (char)Serial.read();
    if (c == '\n' || c == '\r') {
      if (inputBuffer.length() > 0) {
        handleCommand(inputBuffer);
        inputBuffer = "";
      }
    } else {
      inputBuffer += c;
    }
  }
}

void handleCommand(const String& cmd) {
  if (cmd.startsWith("P,")) {
    int firstComma = cmd.indexOf(',');
    int secondComma = cmd.indexOf(',', firstComma + 1);
    if (secondComma > firstComma) {
      int intensity = constrain(cmd.substring(firstComma + 1, secondComma).toInt(), 0, 255);
      unsigned long duration = (unsigned long)constrain(cmd.substring(secondComma + 1).toInt(), 1, 2000);
      analogWrite(HAPTIC_PWM_PIN, intensity);
      pulseEndMs = millis() + duration;
      pulseActive = true;
      Serial.println("OK:P");
    }
  } else if (cmd == "X") {
    analogWrite(HAPTIC_PWM_PIN, 0);
    pulseActive = false;
    Serial.println("OK:X");
  }
}
