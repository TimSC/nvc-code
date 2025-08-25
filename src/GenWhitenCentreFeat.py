import sys
import getopt
sys.path.append("dataFile")
from TableTxtFile import *
from TableBinFile2 import *
from TableStoreFile import *
from OnlineStats import *

def StatsCheck(outTable):
	statsCheck = []
	#First pass, calculate averages and variances
	for i in range(outTable.NumRows()):
		print i
		row = outTable.GetRow(i)
		while len(statsCheck) < len(row):
			statsCheck.append(OnlineVariance())
		for i in range(len(row)):
			statsCheck[i].Data(row[i])

	for i in range(len(statsCheck)):
		print statsCheck[i].mean

if __name__ == "__main__":
	#for arg in sys.argv:
	#	print arg

	try:
		options, remainder = getopt.getopt(sys.argv[1:], '', ['in=', 'out='])

	except getopt.GetoptError:
		pass

	inFile = "features.t2"
	outFile = "featureswhitened.t2"

	for opt, arg in options:
	    if opt in ('--in'):
		inFile = arg
	    if opt in ('--out'):
		outFile = arg
	
	inTable = CreateTableForFile(inFile)
	print "whiten input table size",inTable.NumRows(), inTable.NumCols()

	stats = []
	#print inTable.GetCol(0)

	#First pass, calculate averages and variances
	for i in range(inTable.NumRows()):
		#print i
		row = inTable.GetRow(i)
		while len(stats) < len(row):
			stats.append(OnlineVariance())
		for i in range(len(row)):
			stats[i].Data(row[i])

	variances, stddev = [], []
	for i in range(len(stats)):
		#print stats[i].mean
		variances.append(stats[i].Variance())
		stddev.append(stats[i].Variance() ** 0.5)

	outTable = inTable.CreateTableOfThisType()
	outTable.Open(outFile)
	outTable.PreallocateSize(inTable.NumRows(), inTable.NumCols())

	#Second pass, zero centre and whiten
	for i in range(inTable.NumRows()):
		#print i
		row = list(inTable.GetRow(i))
		for j in range(len(row)):
			stdDeviation = stddev[j]
			if stdDeviation > 0.0:
				val = (row[j] - stats[j].mean) / stddev[j]
			else:
				val = (row[j] - stats[j].mean)
			row[j] = val
		outTable.SetRow(i, row)

	#StatsCheck(outTable)
	#print outTable.GetCol(0)

	print "whiten output table size",outTable.NumRows(), outTable.NumCols()

	
