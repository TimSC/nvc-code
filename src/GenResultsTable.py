import sys
import getopt
sys.path.append("dataFile")
from TableTxtFile import *
from TableBinFile2 import *
from TableStoreFile import *
from ReadNumsFromFile import *


if __name__ == "__main__":
	#for arg in sys.argv:
	#	print arg

	try:
		options, remainder = getopt.getopt(sys.argv[1:], '', ['in=', 'out='])

	except getopt.GetoptError:
		pass

	inFiles = ['../data/perfav-agree.t2','../data/perfav-thinking.t2','../data/perfav-understand.t2','../data/perfav-question.t2']
	labels = ['agree','thinking','understand','question']
	out = 'outtable.csv'
	firstInFiles = 1
	firstLabel = 1	

	for opt, arg in options:
	    if opt in ('--in'):
		if firstInFiles:
			clipInfoFile = []
			firstInFiles = 0
		clipInfoFile = arg
	    if opt in ('--out'):
		out = arg

	outFile = file(out,'wt')
	for i in range(len(inFiles)):
		inData = CreateTableForFile(inFiles[i])
		tableRow = str(labels[i])+"\t%.2f+=%.2f" % (inData.GetTable()[0][0],inData.GetTable()[0][1])
		outFile.write(tableRow+"\n")
		print tableRow

