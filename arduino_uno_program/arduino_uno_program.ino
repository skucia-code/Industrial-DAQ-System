#include <Wire.h> 
#include <LiquidCrystal_I2C.h>

// I2C LCD Configuration: Address 0x27, 16 columns, 2 rows
LiquidCrystal_I2C lcd(0x27, 16, 2); 

const int potPin = A0;          // Analog input pin (potentiometer/sensor)
unsigned long previousMillis = 0;
const long interval = 200;      // Sampling interval in milliseconds

void setup() {
  Serial.begin(9600);           // Initialize UART communication
  
  lcd.init();                   // Initialize HMI (LCD)
  lcd.backlight();
  lcd.setCursor(0, 0);
  lcd.print("SYSTEM STARTING");
  delay(1000);
  lcd.clear();
}

void loop() {
  unsigned long currentMillis = millis();

  // Non-blocking event loop for stable data acquisition
  if (currentMillis - previousMillis >= interval) {
    previousMillis = currentMillis;

    // Data acquisition and mapping
    int rawValue = analogRead(potPin);
    int percent = map(rawValue, 0, 1023, 0, 100);

    // Data transmission via UART (CSV Format: raw,percent)
    Serial.print(rawValue);
    Serial.print(",");
    Serial.println(percent);

    // Local HMI (Human-Machine Interface) update
    lcd.setCursor(0, 0);
    lcd.print("MONITORING LIVE");
    lcd.setCursor(0, 1);
    lcd.print("LOAD: ");
    lcd.print(percent);
    lcd.print("%    "); // Trailing spaces to clear digits from previous cycles
  }
}