import sys
import getopt
import random
sys.path.append("dataFile")
from TableTxtFile import *
from TableBinFile2 import *
from TableStoreFile import *
from ReadNumsFromFile import *
from OnlineStats import *

if __name__ == "__main__":
	#for arg in sys.argv:
	#	print arg

	try:
		options, remainder = getopt.getopt(sys.argv[1:], '', ['in=', 'out='])

	except getopt.GetoptError:
		pass

	inFiles = ['../data/features-whiten1008.t2']
	inFilesFirst = 1
	outFile = "../data/feature-stats.t2"
	
	for opt, arg in options:
	    if opt in ('--in'):
		if inFilesFirst:
			inFiles = []
		inFiles.append(arg)
	    if opt in ('--out'):
		outFile = arg

	#Open feature input and output
	inFeatures = []
	for inFile in inFiles:
		inFeatures.append(CreateTableForFile(inFile))
	outfeatures = CreateBinTableFloat(outFile,32)
	outColWidthSet = 0

	#Initialise calc stats
	statsCalc = []
	for i in range(inFeatures[0].NumCols()):
		statsCalc.append(OnlineVariance())

	#Read features and calc stats
	for features in inFeatures:
		for i in range(features.NumRows()):
			row = features.GetRow(i)
			for i in range(len(row)):
				statsCalc[i].Data(row[i])

	#Write stats to output
	for stats in statsCalc:
		print stats.mean, stats.Variance()

	print "Feature output size",outfeatures.NumRows(), outfeatures.NumCols()



