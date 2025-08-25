import sys
from ReadNumsFromFile import *




class TrackingFile:
	def __init__(self):
		self.data = {}
		self.ids = []

	def Open(self,filename):
		self.data.clear()
		tracking = ReadDataFromFile(filename)
		for line in tracking:
			if len(line) < 5: continue
			frame = int(line[0])
			trackerId = int(line[1])
			trackerType = int(line[2])
			x = float(line[3])
			y = float(line[4])
			
			if frame not in self.data:
				self.data[frame] = {}
			if trackerId not in self.data[frame]:
				self.data[frame][trackerId] = {}
			if trackerId not in self.ids:
				self.ids.append(trackerId)
			self.data[frame][trackerId]['pos'] = [x,y]
			self.data[frame][trackerId]['type'] = trackerType
	
	def GetIds(self): return self.ids

	def GetTable(self,trackerIds):
		out = []
		for frame, data in self.data.iteritems():
			print frame


		return out

