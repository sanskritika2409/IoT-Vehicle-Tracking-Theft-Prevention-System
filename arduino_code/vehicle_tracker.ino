#include <TinyGPS++.h>

TinyGPSPlus gps;

void setup()
{
    Serial.begin(9600);

    Serial.println("Vehicle Tracking System");
}

void loop()
{
    float latitude = 26.8467;
    float longitude = 80.9462;

    Serial.print("Latitude: ");
    Serial.println(latitude);

    Serial.print("Longitude: ");
    Serial.println(longitude);

    delay(2000);
}