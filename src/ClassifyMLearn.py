#!/usr/bin/env python

from svm import *
import sys
sys.path.append("mlearn")
import opencvml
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
		trainFeatureTables.append((CreateTableForFile(filename)))
	trainClassTables = TableJoinedHorizontal()
	for filename in trainclass:
		trainClassTables.append(CreateTableForFile(filename))
	testFeatureTables = TableJoined()
	for filename in testfeature:
		testFeatureTables.append((CreateTableForFile(filename)))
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

	# regression problem
	labels = trainClassTables.GetRow(0)
	samples = trainFeatureTables.GetTable()

	#labels = [0.5, 1.1, 1.2, 2.5]
	#samples = [[0, 0], [0, 1], [1, 0], [1, 1]]
	
	size = len(samples)

	print "Training Model"
	model = opencvml.RandomTree()
	model.regressionMode = 1
	model.regressionAccuracy = 0.0
	model.maxDepth = 10
	model.minSampleCount = 20
	model.Train(samples, labels)
	print "Number of Trees",model.GetNumberOfTrees()

	#Training Performance
	trueLabel = []
	predictedLabel = model.Predict(samples)
	trainingPerf = corrcoef([array(labels),array(predictedLabel)])[0,1]
	print "Training perf",trainingPerf
	
	#Testing Performance
	testLabels = testClassTables.GetRow(0)
	testSamples = testFeatureTables.GetTable()
	predictedLabel = model.Predict(testSamples)
	testPerf = corrcoef([array(testLabels),array(predictedLabel)])[0,1]		
	print "Testing perf",testPerf

	#Save to output
	outTable = CreateTableTxtFloat(outFile)
	outTable.PreallocateSize(1,2)
	outTable.SetRow(0,[testPerf,testFeatureTables.NumRows()])

