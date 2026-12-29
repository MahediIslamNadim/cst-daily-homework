#include <Arduino.h>

// ESP8266 onboard LED is connected to GPIO2 and is active-LOW.
constexpr uint8_t LED_PIN = 2;

void setup() {
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, HIGH); // Start with LED OFF
}

void loop() {
  digitalWrite(LED_PIN, LOW);  // LED ON
  delay(500);
  digitalWrite(LED_PIN, HIGH); // LED OFF
  delay(1000);
  digitalWrite(LED_PIN, LOW);  // LED ON
  delay(1000);
  digitalWrite(LED_PIN, HIGH); // LED OFF
  delay(2000);
}
