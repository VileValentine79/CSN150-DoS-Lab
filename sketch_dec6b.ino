
#include <Adafruit_GFX.h>
#include <Adafruit_ST7789.h>
#include <SPI.h>

#define LCD_MOSI 23
#define LCD_SCLK 18
#define LCD_CS   15
#define LCD_DC   2
#define LCD_RST  4
#define LCD_BL   32

Adafruit_ST7789 tft = Adafruit_ST7789(
  LCD_CS, LCD_DC, LCD_MOSI, LCD_SCLK, LCD_RST
);

void setup() {
  Serial.begin(115200);

  pinMode(LCD_BL, OUTPUT);
  digitalWrite(LCD_BL, HIGH);

  tft.init(170, 320);
  tft.setRotation(1);
  tft.fillScreen(ST77XX_BLACK);
  tft.setTextSize(2);
  tft.setTextColor(ST77XX_WHITE);
  tft.setCursor(10, 30);
  tft.println("DoS SERVER MONITOR");
  tft.setCursor(10, 70);
  tft.println("Waiting for data...");
}

void loop() {
  if (Serial.available()) {
    String data = Serial.readStringUntil('\n');

    int accepted;
    int blocked;

    if (sscanf(data.c_str(), "%d,%d",
               &accepted, &blocked) == 2) {

      tft.fillScreen(ST77XX_BLACK);

      tft.setTextColor(ST77XX_WHITE);
      tft.setCursor(10, 15);
      tft.println("DoS SERVER MONITOR");

      tft.setCursor(10, 50);
      tft.print("Total: ");
      tft.println(accepted + blocked);

      tft.setTextColor(ST77XX_GREEN);
      tft.setCursor(10, 85);
      tft.print("Accepted: ");
      tft.println(accepted);

      tft.setTextColor(ST77XX_RED);
      tft.setCursor(10, 115);
      tft.print("Blocked: ");
      tft.println(blocked);
    }
  }
}



