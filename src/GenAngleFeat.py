import sys
import getopt
import time
import math
sys.path.append("dataFile")
from TrackingFile import *
from TableTxtFile import *
from TableBinFile2 import *
from GenHeurGeoFeat import GeoHeurFeat
from numpy import *

class GeoAngleFeat:
	def __init__(self, trackingIn):
		self.ids = None
		pass

	def CalcFeatures(self, tracking, frameNum):
		
		line = tracking.data[frameNum]
		row = []
		if 0:
			for i in range(len(self.ids)):
				for j in range(len(self.ids)):
					if j <= i: continue
					tracker1 = line[self.ids[i]]
					tracker2 = line[self.ids[j]]
					pos1 = tracker1['pos']
					pos2 = tracker2['pos']

					#v12 = array([pos1[0] - pos2[0],pos1[1] - pos2[1]])
					#Normalise length
					#mag = sqrt(square(v12).sum())
					#if mag > 0.0:
					#	v12 = v12 / mag				
					#Get dot product
					#up = array([0.0,1.0])
					#upDotV = dot(up, v12)
					#row.append(upDotV)

					#y = pos1[1] - pos2[1]
					#x = pos1[0] - pos2[0]
					#angle = math.atan2(y,x)
					#row.append(angle)
		
		for i in range(len(self.ids)):
			tracker1 = line[self.ids[i]]
			C = tracker1['pos']
			A = line[10045]['pos'] # right eye
			B = line[9422]['pos'] # left eye

			c = sqrt(square(array([A[0] - B[0],A[1] - B[1]])).sum())
			a = sqrt(square(array([B[0] - C[0],B[1] - C[1]])).sum())
			b = sqrt(square(array([C[0] - A[0],C[1] - A[1]])).sum())
		
			if (b * c) != 0.0:
				temp = ((a ** 2.0 - b ** 2.0) - c ** 2.0) / (-2.0 * b * c)
				if temp > 1.0: temp = 1.0
				if temp < -1.0: temp = -1.0
				ang = math.acos(temp)
			else:
				ang = 0.0
			row.append(ang)

		#print row
		return row

if __name__ == "__main__":
	#for arg in sys.argv:
	#	print arg

	try:
		options, remainder = getopt.getopt(sys.argv[1:], '', ['tracking=', 'trackids=', 'outfeat='])

	except getopt.GetoptError:
		pass

	trackingFile = "../inputs/1008.csv"
	idFile = "trackingids.t2"
	outFile = "features.t2"

	for opt, arg in options:
	    if opt in ('--tracking'):
		trackingFile = arg
	    if opt in ('--trackids'):
		idFile = arg
	    if opt in ('--outfeat'):
		outFile = arg

	out = CreateTableTxtInt(idFile)
	ids = out.GetRow(0)

	tracking = TrackingFile()
	tracking.Open(trackingFile)
	#print tracking.GetIds()

	geoAlgFeat = GeoAngleFeat(tracking)
	geoAlgFeat.ids = ids

	#Open output file
	outTable = CreateBinTableFloat(outFile, 32)

	firstRow = 1
	for frameNum, line in tracking.data.iteritems():
		#t = Timer("row = geoAlgFeat.CalcFeatures(tracking, frameNum)")
		#print "exec time",t.timeit()
		repeat = 1
		startTime = time.clock()
		for i in range(repeat):
			row = geoAlgFeat.CalcFeatures(tracking, frameNum)
		endTime = time.clock()
		#print "Time elapsed",(endTime-startTime)/float(repeat)

		#print row
		#print frameNum, len(row)
		if firstRow:
			outTable.PreallocateSize(len(tracking.data), len(row))
		outTable.SetRow(frameNum, row)
		firstRow = 0
	
	print "Feature output size",outTable.NumRows(), outTable.NumCols()

