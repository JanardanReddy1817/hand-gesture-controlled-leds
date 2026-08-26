#include <Arduino.h>
#include <WiFi.h>
#include <HTTPClient.h>

// ======================================================
// WiFi
// ======================================================

const char* WIFI_SSID = "Wokwi-GUEST";
const char* WIFI_PASSWORD = "";

// Python server running on your Windows PC
const char* SERVER_URL = "http://host.wokwi.internal:5000/gesture";

// ======================================================
// LEDs
// ======================================================

const uint8_t LED_PINS[] = {23, 22, 21, 19, 18};
const uint8_t LED_COUNT = 5;

// ======================================================
// Apply gesture
// ======================================================

void applyGesture(int fingers) {

  fingers = constrain(fingers, 0, 5);

  for (uint8_t i = 0; i < LED_COUNT; i++) {

    if (i < fingers) {
      digitalWrite(LED_PINS[i], HIGH);
    }
    else {
      digitalWrite(LED_PINS[i], LOW);
    }
  }
}

// ======================================================
// Connect WiFi
// ======================================================

// void connectWiFi() {

//   Serial.println("Connecting to Wokwi WiFi...");

//   WiFi.begin(WIFI_SSID, WIFI_PASSWORD);

//   while (WiFi.status() != WL_CONNECTED) {

//     delay(500);

//     Serial.print(".");
//   }

//   Serial.println();
//   Serial.println("WiFi connected!");

//   Serial.print("ESP32 IP: ");
//   Serial.println(WiFi.localIP());
// }
void connectWiFi() {

  Serial.println("Connecting to Wokwi WiFi...");

  WiFi.mode(WIFI_STA);

  // Wokwi-GUEST uses channel 6
  WiFi.begin("Wokwi-GUEST", "", 6);

  int attempts = 0;

  while (WiFi.status() != WL_CONNECTED && attempts < 40) {

    delay(250);

    Serial.print(".");

    attempts++;
  }

  Serial.println();

  if (WiFi.status() == WL_CONNECTED) {

    Serial.println("WiFi connected!");

    Serial.print("ESP32 IP: ");
    Serial.println(WiFi.localIP());

  } else {

    Serial.println("WiFi connection FAILED");
    Serial.print("WiFi status: ");
    Serial.println(WiFi.status());
  }
}
// ======================================================
// Get gesture from Python
// ======================================================

int getGesture() {

  HTTPClient http;

  http.begin(SERVER_URL);

  int httpCode = http.GET();

  if (httpCode == HTTP_CODE_OK) {

    String response = http.getString();

    response.trim();

    int gesture = response.toInt();

    http.end();

    return constrain(gesture, 0, 5);
  }

  http.end();

  return -1;
}

// ======================================================
// Setup
// ======================================================

void setup() {

  Serial.begin(115200);

  // LEDs
  for (uint8_t i = 0; i < LED_COUNT; i++) {

    pinMode(LED_PINS[i], OUTPUT);

    digitalWrite(LED_PINS[i], LOW);
  }

  // WiFi
  connectWiFi();

  Serial.println("Gesture controller ready");
}

// ======================================================
// Main loop
// ======================================================

void loop() {

  static int lastGesture = -1;

  int gesture = getGesture();

  if (gesture >= 0) {

    if (gesture != lastGesture) {

      applyGesture(gesture);

      Serial.print("Gesture received: ");

      Serial.println(gesture);

      lastGesture = gesture;
    }
  }

  delay(100);
}
// #include <Arduino.h>

// const uint8_t LED_PINS[] = {23, 22, 21, 19, 18};
// const uint8_t LED_COUNT = 5;

// void applyGesture(int fingers) {
//   for (uint8_t i = 0; i < LED_COUNT; i++) {
//     digitalWrite(LED_PINS[i], (i < fingers) ? HIGH : LOW);
//   }
// }

// void setup() {
//   Serial.begin(115200);

//   for (uint8_t i = 0; i < LED_COUNT; i++) {
//     pinMode(LED_PINS[i], OUTPUT);
//     digitalWrite(LED_PINS[i], LOW);
//   }

//   Serial.println("READY");
//   Serial.println("Type GESTURE:0 to GESTURE:5");
// }

// // void loop() {

// //   if (Serial.available()) {

// //     String command = Serial.readStringUntil('\n');
// //     command.trim();

// //     Serial.print("RX: [");
// //     Serial.print(command);
// //     Serial.println("]");

// //     if (command.startsWith("GESTURE:")) {

// //       int fingers = command.substring(8).toInt();
// //       fingers = constrain(fingers, 0, 5);

// //       applyGesture(fingers);

// //       Serial.print("APPLIED: ");
// //       Serial.println(fingers);
// //     }
// //   }
// // }


// void loop() {
//   Serial.println("ALIVE");
//   delay(1000);

//   if (Serial.available()) {
//     String command = Serial.readStringUntil('\n');
//     command.trim();

//     Serial.print("RX: [");
//     Serial.print(command);
//     Serial.println("]");

//     if (command.startsWith("GESTURE:")) {
//       int fingers = command.substring(8).toInt();
//       fingers = constrain(fingers, 0, 5);

//       applyGesture(fingers);

//       Serial.print("APPLIED: ");
//       Serial.println(fingers);
//     }
//   }
// }


