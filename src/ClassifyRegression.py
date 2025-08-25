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
	
	#print trainFeatureTables.NumRows(),trainFeatureTables.NumCols()
	#print trainClassTables.NumRows(),trainClassTables.NumCols()
	if trainFeatureTables.NumRows() != trainClassTables.NumCols():
		raise Exception("Training features and labels don't have the same number of samples")
	#print testFeatureTables.NumRows(),testFeatureTables.NumCols()
	#print testClassTables.NumRows(),testClassTables.NumCols()
	if trainFeatureTables.NumRows() != trainClassTables.NumCols():
		raise Exception("Testing features and labels don't have the same number of samples")
	
	#features = matrix([[1,2,3,4,5],[2,3,4,5,6],[3,4,4,5,6],[8,7,5,3,5],[6,3,2,6,7],[3,5,3,7,5]]).T
	#labels = matrix([138,130,119,145,185,143])
	trainFeatures = matrix(trainFeatureTables.GetTable()).T
	trainLabels = trainClassTables.GetRow(0)
	labels = matrix(trainLabels)

	pseudoinverse = (trainFeatures.T * trainFeatures).I * trainFeatures.T
	m = labels * pseudoinverse
	
	testFeatures = matrix(testFeatureTables.GetTable()).T

	predictTrainM = m * trainFeatures
	predictTrain = list(array(predictTrainM)[0])

	predictM = m * testFeatures
	predictTest = list(array(predictM)[0])
	
	#Training Error
	trueLabel = []
	predictedLabel = []
	for i in range(len(predictTrain)):
		#print predictTrain[i], trainLabels[i]
		predictedLabel.append(predictTrain[i])
		trueLabel.append(trainLabels[i])
	trainPerf = corrcoef([array(trueLabel),array(predictedLabel)])[0,1]	
	print "Training performance\t",trainPerf

	#Testing Error
	trueLabel = []
	predictedLabel = []
	trueLabels = testClassTables.GetRow(0)
	for i in range(len(predictTest)):
		predictedLabel.append(predictTest[i])
		trueLabel.append(trueLabels[i])
	testPerf = corrcoef([array(trueLabel),array(predictedLabel)])[0,1]
	print "Test performance\t",testPerf

	#Save output
	outTable = CreateTableTxtFloat(outFile)
	outTable.PreallocateSize(1,2)
	outTable.SetRow(0,[testPerf,testFeatureTables.NumRows()])

