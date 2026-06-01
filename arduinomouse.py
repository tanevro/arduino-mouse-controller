import serial
import time
import pyautogui as mouse

mouse.PAUSE = 0
mouse.FAILSAFE = False



def getData():
	data = arduino.readline().decode('utf-8').strip()  # read line, decode to string
	print(data)
	arr = data.split(',')
	ints = []
	for i in arr:
		ints.append(int(i))
	return ints

def arduino_map(x, in_min, in_max, out_min, out_max):
    return (x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min

def helper_map(x):
	return arduino_map(x,0,1023,-30,30)

####### !!!
## edit the port to match your arduino port
arduino = serial.Serial(port='/dev/cu.usbserial-210', baudrate=115200, timeout=.01)

dragging = False
drag_arr = []
for i in range(10):
	drag_arr.append(1)

while True:
	if arduino.in_waiting > 0: 
		arduino.reset_input_buffer()

	      # check if data is available
		data = getData()
	#try:
		x = data[0]
		y = data[1]
		sw = data[2]

		x = helper_map(x)
		y = helper_map(y) * -1

		if dragging == False:
			mouse.mouseUp()
			if abs(x) > 1.5 or abs(y) > 1.5:
				mouse.move(x,y)
			if sw == 0:
				mouse.click()
		else:
			if abs(x) > 1.5 or abs(y) > 1.5:
				mouse.mouseDown()
				mouse.move(x, y, _pause=False)
				

		drag_arr.pop(0)
		drag_arr.append(sw)
		sum_arr = sum(drag_arr)
		len_arr = len(drag_arr)
		if sum_arr/len_arr == 0:
			dragging = True
		else:
			dragging = False

	#except:
		



