import sys
import getopt
sys.path.append("dataFile")
from TableTxtFile import *
from TableBinFile2 import *
from TableStoreFile import *
from TableJoined import *
from TableCached import *
from numpy import *

if __name__ == "__main__":
	try:
		options, remainder = getopt.getopt(sys.argv[1:], '', ['trainfeature=','trainclass=','testfeature=','testclass=','out='])

	except getopt.GetoptError:
		pass

	trainfeature = ['../data/featuresx0.t2']
	trainclass = ['../data/gndthinking0.t2']	

	testfeature = ['../data/featuresx1.t2']
	testclass = ['../data/gndthinking1.t2']

	outFile = "classify-result.t2"

	firstTrainF = 1
	firstTrainC = 1
	firstTestF = 1
	firstTestC = 1
	for opt, arg in options:
	    if opt in ('--trainfeature'):
		if firstTrainF:
			trainfeature = []
		trainfeature.append(arg)
		firstTrainF = 0
	    if opt in ('--trainclass'):
		if firstTrainC:
			trainclass = []
		trainclass.append(arg)
		firstTrainC = 0
	    if opt in ('--testfeature'):
		if firstTestF:
			testfeature = []
		testfeature.append(arg)
		firstTestF = 0
	    if opt in ('--testclass'):
		if firstTestC:
			testclass = []		
		testclass.append(arg)
		firstTestC = 0
	    if opt in ('--out'):
		outFile = arg

	#Open features and class labels	
	trainFeatureTables = TableJoined()
	for filename in trainfeature:
		trainFeatureTables.append(TableCached(CreateTableForFile(filename)))
	trainClassTables = TableJoinedHorizontal()
	for filename in trainclass:
		trainClassTables.append(CreateTableForFile(filename))
	testFeatureTables = TableJoined()
	for filename in testfeature:
		testFeatureTables.append(TableCached(CreateTableForFile(filename)))
	testClassTables = TableJoinedHorizontal()
	for filename in testclass:
		testClassTables.append(CreateTableForFile(filename))	

	#test = CreateTableForFile('../data/gndthinking1.t2')
	#print "test",test.NumRows(),test.NumCols()
	
	print trainFeatureTables.NumRows(),trainFeatureTables.NumCols()
	print trainClassTables.NumRows(),trainClassTables.NumCols()
	if trainFeatureTables.NumRows() != trainClassTables.NumCols():
		raise Exception("Training features and labels don't have the same number of samples")
	print testFeatureTables.NumRows(),testFeatureTables.NumCols()
	print testClassTables.NumRows(),testClassTables.NumCols()
	if trainFeatureTables.NumRows() != trainClassTables.NumCols():
		raise Exception("Testing features and labels don't have the same number of samples")
	
	trueLabel = []
	predictedLabel = []
	#info = CreateTableTxtFloat(outFile)
	#info.PreallocateSize(0,2)

	#For each test sample, get feature
	for i in range(testFeatureTables.NumRows()):
		testFeature = testFeatureTables.GetRow(i)
		testLabel = testClassTables.GetCol(i)[0]
		#print "test sample point",i,"of",testFeatureTables.NumRows(),"label:", testLabel		
		#print array(testFeature)
	
		#Compare to each train feature, get nearest neighbour
		bestDist = None
		bestFeature = None
		bestIndex = None
		bestLabel = None
		for j in range(trainFeatureTables.NumRows()):
			trainFeature = trainFeatureTables.GetRow(j)
			trainLabel = trainClassTables.GetCol(j)[0]
	
			#Calc cartesian distance
			diff = array(testFeature) - array(trainFeature)
			diffSq = diff * diff
			distance = diffSq.sum()

			if bestDist == None or bestDist > distance:
				bestDist = distance
				bestFeature = trainFeature
				bestIndex = j
				bestLabel = trainLabel
				#print bestDist, trainLabel
		#print "result",bestDist, bestLabel, bestIndex
		#print array(bestFeature)
		trueLabel.append(testLabel)
		predictedLabel.append(bestLabel)
		#info.SetRow(info.NumRows(), [testLabel,bestLabel])
		#info.Save()

	outTable = CreateTableTxtFloat(outFile)
	outTable.PreallocateSize(1,2)
	print corrcoef([array(trueLabel),array(predictedLabel)])[0,1]
	coperf = corrcoef([array(trueLabel),array(predictedLabel)])[0,1]
	outTable.SetRow(0,[coperf, testFeatureTables.NumRows()])

