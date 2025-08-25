import sys
import getopt
import random
sys.path.append("dataFile")
from TrackingFile import *
from TableTxtFile import *
from TableBinFile2 import *

if __name__ == "__main__":
	#for arg in sys.argv:
	#	print arg

	try:
		options, remainder = getopt.getopt(sys.argv[1:], '', ['info=', 'groups=', 'out='])

	except getopt.GetoptError:
		pass

	clipInfoFile = '../inputs/time_offsets.csv'
	numGroups = 2
	outFile = "../data/groupsAssigned.t2"

	for opt, arg in options:
	    if opt in ('--info'):
		clipInfoFile = arg
	    if opt in ('--groups'):
		numGroups = int(arg)
	    if opt in ('--out'):
		outFile = arg

	clipInfo = ReadDataFromFile(clipInfoFile)
	clipInfo.pop(0)
	#print clipInfo

	subjects = []
	for line in clipInfo:
		subjectId = line[4][1:10]
		if subjectId not in subjects:
			subjects.append(subjectId)

	random.shuffle(subjects)
	
	groupAssigned = []
	for i in range(len(subjects)):
		group = i % numGroups
		groupAssigned.append(group)
		print subjects[i], group
	

	outTable = CreateTableTxtStr(outFile)
	outTable.PreallocateSize(len(subjects), 2)
	for i in range(len(subjects)):
		outTable.SetRow(i,[subjects[i], groupAssigned[i]])

