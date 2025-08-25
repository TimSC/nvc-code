#!/usr/bin/env python

from svm import *
from svmutil import *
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
		options, remainder = getopt.getopt(sys.argv[1:], '', ['trainfeature=','trainclass=','testfeature=','testclass=','out=','predictTestOut='])

	except getopt.GetoptError:
		pass

	trainfeature = ['../data/featuresx0.t2']
	trainclass = ['../data/gndthinking0.t2']	

	testfeature = ['../data/featuresx1.t2']
	testclass = ['../data/gndthinking1.t2']

	outFile = "classify-result.t2"
	outPredictTest = None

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
	    if opt in ('--predictTestOut'):
		outPredictTest = arg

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
	#print len(trainFeatureTables.tables), len(trainClassTables.tables)
	#print trainClassTables.NumCols()

	#print trainFeatureTables.NumRows(),trainFeatureTables.NumCols()
	#print trainClassTables.NumRows(),trainClassTables.NumCols()
	if trainFeatureTables.NumRows() != trainClassTables.NumCols():
		print "num train feature rows, labels: ",str(trainFeatureTables.NumRows()), str(trainClassTables.NumCols())
		raise Exception("Training features and labels don't have the same number of samples")
	#print testFeatureTables.NumRows(),testFeatureTables.NumCols()
	#print testClassTables.NumRows(),testClassTables.NumCols()
	if testFeatureTables.NumRows() != testClassTables.NumCols():
		print "num test feature rows, labels: ",str(testFeatureTables.NumRows()), str(testClassTables.NumCols())
		raise Exception("Testing features and labels don't have the same number of samples")

	# regression problem
	labels = trainClassTables.GetRow(0)
	samples = trainFeatureTables.GetTable()

	#labels = [0.5, 1.1, 1.2, 2.5]
	#samples = [[0, 0], [0, 1], [1, 0], [1, 1]]
	problem = svm_problem(labels, samples);
	size = len(samples)

	print "Training SVM"

	#NU_SVR EPSILON_SVR
	#param = svm_parameter(kernel_type = RBF, C=0.1, svm_type=EPSILON_SVR)
	#param = svm_parameter(kernel_type = RBF, C=1.0, svm_type=NU_SVR)
	param = svm_parameter("-s 4 -t 2 -c 1.0")
	model = svm_train(problem, param)

	print "Numer of Classes:", model.get_nr_class()

	#Training Performance
	trueLabel = []
	predictedLabel = []
	for i in range(len(samples)):
		trueLabel.append(labels[i])

		(p_label, p_acc, p_val) = svm_predict([labels[i]],[samples[i]],model)
		predictedLabel.append(p_label[0])

	trainingPerf = corrcoef([array(trueLabel),array(predictedLabel)])[0,1]
	print "Training perf",trainingPerf

	#Testing Performance
	testLabels = testClassTables.GetRow(0)
	testSamples = testFeatureTables.GetTable()
	trueLabel = []
	predictedLabel = []
	for i in range(len(testSamples)):
		#print len(testLabels), len(testSamples), i
		trueLabel.append(testLabels[i])

		(p_label, p_acc, p_val) = svm_predict([labels[i]],[testSamples[i]],model)
		predictedLabel.append(p_label[0])

	#Calc correl
	testPerf = corrcoef([array(trueLabel),array(predictedLabel)])[0,1]		
	print "Testing correl perf",testPerf

	#Calc average error
	avErr = OnlineVariance()
	for t,p in zip(trueLabel, predictedLabel):
		avErr.Data(abs(t-p))
	print "Testing av err",avErr.mean

	#If specified, write predicted labels to output	
	outPredictTestTable = None
	if outPredictTest != None:
		outPredictTestTable = CreateTableTxtFloat(outPredictTest)
		outPredictTestTable.PreallocateSize(0,2)
		for predict,true in zip(predictedLabel, trueLabel):
			outPredictTestTable.SetRow(outPredictTestTable.NumRows(), [predict, true])

	#Save performance to output
	outTable = CreateTableTxtFloat(outFile)
	outTable.PreallocateSize(1,3)
	outTable.SetRow(0,[testPerf,testFeatureTables.NumRows(),avErr.mean])

