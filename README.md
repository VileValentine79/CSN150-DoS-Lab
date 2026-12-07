
# CSN 150 - DoS Stress Test and Mitigation

## Project Overview

The purpose of this project is to demonstrate how excessive requests can affect a web server and how rate-limiting can be used as a protection mechanism against denial-of-service (DoS) attacks.

I created a local web server using Python and programmed an ESP32 to display the results of the tests.

## Hardware and Software

- ESP32-WROOM-32
- ST7789 LCD display
- USB-C cable
- Arduino IDE
- Visual Studio Code
- Python
- PySerial
- Adafruit GFX and ST7789 libraries

## Project Files

- server.py: Runs the local web server with rate-limiting.
- test.py: Tests the server and sends the results to the ESP32.
- monitor.py: Tests communication between Python and the ESP32.
- sketch_dec6b.ino: Controls the ESP32 display.
- Research document: Contains research and possible approaches.

## How to Run the Project

1. Install Python and Arduino IDE.
2. Install PySerial using:

   python -m pip install pyserial

3. Install the Adafruit display libraries in Arduino IDE.
4. Upload sketch_dec6b.ino to the ESP32.
5. Close Arduino IDE to release the serial port.
6. Connect the ESP32 through USB.
7. Verify the COM port and update test.py if necessary.
8. Open a terminal and run:

   python server.py

9. Open a second terminal and run:

   python test.py

10. Observe the results on the ESP32 screen.

## Experimental Results

| Test | Accepted | Blocked |
| --- | --- | --- |
| Without protection | 12 | 0 |
| With rate-limiting | 5 | 7 |

After implementing rate-limiting, the server blocked 58.3% of the submitted requests.

The ESP32 successfully displayed the actual results received from Python.

## Conclusion

This project demonstrates how rate-limiting can restrict excessive requests to a web server. It also demonstrates communication between Python and an ESP32 through a USB serial connection.

The prototype successfully demonstrates mitigation, but full server exhaustion was not tested.

## Disclaimer

This project was developed for educational purposes. All tests were performed on my own local server at 127.0.0.1. No external networks or devices were attacked.
