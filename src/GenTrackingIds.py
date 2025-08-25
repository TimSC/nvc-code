import sys
import getopt
sys.path.append("dataFile")
from TrackingFile import *
from TableTxtFile import *
from TableBinFile2 import *



if __name__ == "__main__":
	#for arg in sys.argv:
	#	print arg

	try:
		options, remainder = getopt.getopt(sys.argv[1:], '', ['tracking=', 'outids='])

	except getopt.GetoptError:
		pass

	trackingFile = "../inputs/1008.csv"
	outFile = "trackingids.t2"

	for opt, arg in options:
	    if opt in ('--tracking'):
		trackingFile = arg
	    if opt in ('--outids'):
		outFile = arg

	tracking = TrackingFile()
	tracking.Open(trackingFile)
	print tracking.GetIds()

	ids = tracking.GetIds()
	out = CreateTableTxtInt(outFile)
	out.PreallocateSize(1,len(ids))
	out.SetRow(0, ids)

