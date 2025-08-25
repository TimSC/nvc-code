#!/usr/bin/env python

#from svm import *
import sys
import getopt
sys.path.append("dataFile")
from TableTxtFile import *
from TableBinFile2 import *
from TableStoreFile import *
from TableJoined import *
from TableCached import *
from numpy import *
from OnlineStats import *

if __name__ == "__main__":
	try:
		options, remainder = getopt.getopt(sys.argv[1:], '', ['result=','out='])

	except getopt.GetoptError:
		pass

	results = ['../data/perfthinking0.t2','../data/perfthinking1.t2']
	outFile = "crossval-av-result.t2"

	firstResults = 1
	for opt, arg in options:
	    if opt in ('--result'):
		if firstResults:
			results = []
		results.append(arg)
		firstResults = 0
	    if opt in ('--out'):
		outFile = arg

	stats = OnlineVariance()
	
	for res in results:
		resTable = CreateTableForFile(res)
		performance = resTable.GetVal(0,0)
		weight = resTable.GetVal(0,1)
		#print performance, weight
		
		#This type of weighting is quick and dirty (and only works for integers):
		for i in range(int(round(weight))):
			stats.Data(performance)
		#print resTable.GetTable()
		#print performance

	outTable = CreateTableTxtFloat(outFile)
	outTable.PreallocateSize(1,3)
	outTable.SetRow(0,[stats.mean, stats.Variance()**0.5, stats.n])

