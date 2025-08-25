import sys
import getopt
sys.path.append("dataFile")
from TrackingFile import *
from TableTxtFile import *
from TableBinFile2 import *
from GenHeurGeoFeat import GeoHeurFeat
from GenAlgGeoFeat import GeoAlgFeat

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

	geoAlgFeat = GeoAlgFeat(tracking)
	geoHeurFeat = GeoHeurFeat(tracking)
	geoAlgFeat.ids = ids

	#Open output file
	outTable = CreateBinTableFloat(outFile, 32)

	firstRow = 1
	for frameNum, line in tracking.data.iteritems():
		row = geoAlgFeat.CalcFeatures(tracking, frameNum)
		row.extend(geoHeurFeat.CalcFeatures(tracking, frameNum))

				#print pos,
		#print row
		#print frameNum, len(row)
		if firstRow:
			outTable.PreallocateSize(len(tracking.data), len(row))
		outTable.SetRow(frameNum, row)
		firstRow = 0
	
	print "Feature output size",outTable.NumRows(), outTable.NumCols()

