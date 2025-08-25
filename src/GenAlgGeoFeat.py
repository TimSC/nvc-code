import sys
import getopt
sys.path.append("dataFile")
from TrackingFile import *
from TableTxtFile import *
from TableBinFile2 import *
from GenHeurGeoFeat import GeoHeurFeat

class GeoAlgFeat:
	def __init__(self, trackingIn):
		self.ids = None
		pass

	def CalcFeatures(self, tracking, frameNum):
		line = tracking.data[frameNum]
		row = []
		for i in range(len(self.ids)):
			for j in range(len(self.ids)):
				if j <= i: continue
				tracker1 = line[self.ids[i]]
				tracker2 = line[self.ids[j]]
				pos1 = tracker1['pos']
				pos2 = tracker2['pos']
				dist = ((pos1[0] - pos2[0]) ** 2 + (pos1[1] - pos2[1]) ** 2)**0.5
				row.append(dist)
		return row

if __name__ == "__main__":
	#for arg in sys.argv:
	#	print arg

	try:
		options, remainder = getopt.getopt(sys.argv[1:], '', ['tracking=', 'trackids=', 'outfeat='])

	except getopt.GetoptError:
		pass

	trackingFile = "/home/ts00051/Desktop/olddesk/burn/results/tracking-out-raw/1008.csv"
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

	geoAlgFeat = GeoAlgFeat(tracking)
	geoAlgFeat.ids = ids

	#Open output file
	outTable = CreateBinTableFloat(outFile, 32)

	firstRow = 1
	for frameNum, line in tracking.data.iteritems():
		row = geoAlgFeat.CalcFeatures(tracking, frameNum)

		#print row
		#print frameNum, len(row)
		if firstRow:
			outTable.PreallocateSize(len(tracking.data), len(row))
		outTable.SetRow(frameNum, row)
		firstRow = 0
	
	print "Feature output size",outTable.NumRows(), outTable.NumCols()

