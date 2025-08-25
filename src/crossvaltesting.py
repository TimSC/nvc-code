from subprocess import call
import getopt
import sys
import threading
import time

numGroups = 8
groupsFile = '../data/groupsAssigned.t2'
groupsArg = "--groups="+groupsFile

splitOpts = '--clipav'
featuresStr = "--features=../data/features-whiten1008.t2 --features=../data/features-whiten1011.t2 "\
+"--features=../data/features-whiten2008.t2 --features=../data/features-whiten2011.t2 "\
+"--features=../data/features-whiten3008.t2 --features=../data/features-whiten3011.t2 "\
+"--features=../data/features-whiten6008.t2 --features=../data/features-whiten6011.t2"
subjectStr = "--subject conv1.008 --subject conv1.011 --subject conv2.008 --subject conv2.011 "\
+"--subject conv3.008 --subject conv3.011 --subject conv6.008 --subject conv6.011"
filterOpts = featuresStr+' '+subjectStr+' '+splitOpts

class Run( threading.Thread ):
	def __init__(self, cmdIn):
		threading.Thread.__init__(self)
		self.cmd = cmdIn
		self.start()
	def run(self):
		call(self.cmd)

def WaitForThreads():
	while threading.activeCount()>1:
		time.sleep(1)

def InitCommonData():

	if 1:
		cmd = 'python GenSplitSubjects.py --groups='+str(numGroups)+' --out='+groupsFile
		call(cmd.split(" "))
	if 1:
		cmd = 'python GenTrackingIds.py'
		call(cmd.split(" "))

		featuresProg = "nice python GenAlgGeoFeat.py"
		#featuresProg = "nice python GenAngleFeat.py"
		#featuresProg = "nice python GenHeurGeoFeat.py"
		#featuresProg = "nice python GenCombinedGeoFeat.py"
		#for te in test:
		#	featuresProg = featuresProg + " --disable="+str(te)

		cmd = featuresProg+' --tracking=../inputs/1008.csv --out=../data/features1008.t2'
		Run(cmd.split(" "))
		cmd = featuresProg+' --tracking=../inputs/1011.csv --out=../data/features1011.t2'
		Run(cmd.split(" "))
		WaitForThreads()
		cmd = featuresProg+' --tracking=../inputs/2008.csv --out=../data/features2008.t2'
		Run(cmd.split(" "))
		cmd = featuresProg+' --tracking=../inputs/2011.csv --out=../data/features2011.t2'
		Run(cmd.split(" "))
		WaitForThreads()
		cmd = featuresProg+' --tracking=../inputs/3008.csv --out=../data/features3008.t2'
		Run(cmd.split(" "))
		cmd = featuresProg+' --tracking=../inputs/3011.csv --out=../data/features3011.t2'
		Run(cmd.split(" "))
		WaitForThreads()
		cmd = featuresProg+' --tracking=../inputs/6008.csv --out=../data/features6008.t2'
		Run(cmd.split(" "))
		cmd = featuresProg+' --tracking=../inputs/6011.csv --out=../data/features6011.t2'
		Run(cmd.split(" "))
		WaitForThreads()
	if 1:
		cmd = 'nice python GenWhitenCentreFeat.py --in=../data/features1008.t2 --out=../data/features-whiten1008.t2'
		Run(cmd.split(" "))
		cmd = 'nice python GenWhitenCentreFeat.py --in=../data/features1011.t2 --out=../data/features-whiten1011.t2'
		Run(cmd.split(" "))
		cmd = 'nice python GenWhitenCentreFeat.py --in=../data/features2008.t2 --out=../data/features-whiten2008.t2'
		Run(cmd.split(" "))
		cmd = 'nice python GenWhitenCentreFeat.py --in=../data/features2011.t2 --out=../data/features-whiten2011.t2'
		Run(cmd.split(" "))
		cmd = 'nice python GenWhitenCentreFeat.py --in=../data/features3008.t2 --out=../data/features-whiten3008.t2'
		Run(cmd.split(" "))
		cmd = 'nice python GenWhitenCentreFeat.py --in=../data/features3011.t2 --out=../data/features-whiten3011.t2'
		Run(cmd.split(" "))
		cmd = 'nice python GenWhitenCentreFeat.py --in=../data/features6008.t2 --out=../data/features-whiten6008.t2'
		Run(cmd.split(" "))
		cmd = 'nice python GenWhitenCentreFeat.py --in=../data/features6011.t2 --out=../data/features-whiten6011.t2'
		Run(cmd.split(" "))

		WaitForThreads()

	if 1:
		for i in range(numGroups):
			cmd = 'nice python GenGroupFilter.py '+filterOpts+' --select='+str(i)+' --out=../data/featuresx'+str(i)+'.t2 '+groupsArg
			Run(cmd.split(" "))
			#cmd = 'python GenGroupFilterHist.py '+filterOpts+' --select='+str(i)+' --out=../data/featuresx'+str(i)+'.t2 '+groupsArg
			#call(cmd.split(" "))
		WaitForThreads()

if __name__ == "__main__":
	
	try:
		options, remainder = getopt.getopt(sys.argv[1:], '', ['testculture=','trainculture=','limitvotes=','teststr=','limittrainvotes='])
	except getopt.GetoptError:
		pass

	
	
	categories = ["agree", "thinking", "understand", "question"]
	
	testculture=None
	trainculture=None

	test = []
	for opt, arg in options:
	    if opt in ('--test'):
		test.append(int(arg))
	    if opt in ('--testculture'):
		testculture=(arg)
	    if opt in ('--trainculture'):
		trainculture=(arg)
	    if opt in ('--teststr'):
		teststr=(arg)


	if 1:	
		surveyOptions = ""
		if len(test) > 0:
			surveyOptions = surveyOptions + " --maxvotes="+str(test[0])
		print "Generating Survey Averages"
		for cate in categories:
			cmd = 'nice python GenSurveyScores.py --category='+cate+' --out=../data/survey-train-'+cate+'.t2' + surveyOptions
			cmdSplit = cmd.split(" ")
			if trainculture != None:
				cmdSplit.append('--filter="'+trainculture+'"')
			#cmdSplit.append('--filter="GBR"')
			#cmdSplit.append('--filter="IND"')
			#cmdSplit.append('--filter="KEN"')
			#cmdSplit.append('--filter="USA"')
			Run(cmdSplit)

		for cate in categories:
			cmd = 'nice python GenSurveyScores.py --category='+cate+' --out=../data/survey-test-'+cate+'.t2' + surveyOptions
			cmdSplit = cmd.split(" ")
			if testculture != None:
				cmdSplit.append('--filter="'+testculture+'"')
			#cmdSplit.append('--filter="GBR"')
			#cmdSplit.append('--filter="IND"')
			#cmdSplit.append('--filter="KEN"')
			#cmdSplit.append('--filter="USA"')
			Run(cmdSplit)
		WaitForThreads()

		print "Generating Features Ground Truth"
		for i in range(numGroups):
			for cate in categories:
				cmd ='nice python GenGndTruth.py --survey=../data/survey-train-'+cate\
				+'.t2 --select='+str(i)+' --out=../data/gnd-train-'+cate+str(i)+'.t2 ' + splitOpts+' '+groupsArg
				Run(cmd.split(" "))
				WaitForThreads()
		for i in range(numGroups):
			for cate in categories:
				cmd ='nice python GenGndTruth.py --survey=../data/survey-test-'+cate\
				+'.t2 --select='+str(i)+' --out=../data/gnd-test-'+cate+str(i)+'.t2 ' + splitOpts+' '+groupsArg
				Run(cmd.split(" "))
				WaitForThreads()
		for i in range(numGroups):
			for cate in categories:
				cmd ='nice python GenFeatureInfo.py --select='+str(i)+' --out=../data/featureinfo'+cate+str(i)+'.t2 '+groupsArg
				Run(cmd.split(" "))
				WaitForThreads()
		WaitForThreads()

	
	if 1:
		print "Doing regression"

		#classifer = "ClassifyNN.py"
		classifer = "ClassifyLibSvmNewApi.py"
		#classifer = "ClassifyRegression.py"
		#classifer = "ClassifyMLearn.py"
	
		featureDataFiles = []
		for i in range(numGroups):
			featureDataFiles.append('../data/featuresx'+str(i)+'.t2')

		avResultFiles = []
		for category in categories:
			performanceFiles = []	
			for i in range(len(featureDataFiles)):

				trainingFeatures = []
				testingFeatures = []
				trainingLabels = []
				testingLabels = []
				performanceFileOutput = "../data/perf"+category+str(i)+".t2"
				performanceFiles.append(performanceFileOutput)

				for j in range(len(featureDataFiles)):
					if i == j:
						testingFeatures.append(featureDataFiles[j])
						testingLabels.append("../data/gnd-test-"+category+str(j)+".t2")
					else:
						trainingFeatures.append(featureDataFiles[j])
						trainingLabels.append("../data/gnd-train-"+category+str(j)+".t2")

				cmd = "nice python "+classifer
				for fi in trainingLabels:
					cmd = cmd + " --trainclass="+fi
				for fi in trainingFeatures:
					cmd = cmd + " --trainfeature="+fi
				for fi in testingLabels:
					cmd = cmd + " --testclass="+fi
				for fi in testingFeatures:
					cmd = cmd + " --testfeature="+fi
				cmd = cmd + " --out="+performanceFileOutput
				cmd = cmd + " --predictTestOut="+"../data/predict-"+category+str(i)+".t2"
				print cmd
				Run(cmd.split(" "))

			WaitForThreads()

			#cmd = "nice python "+classifer+" --trainclass=../data/gnd"+category+"1.t2 --trainfeature=../data/featuresx1.t2"+\
			#" --testclass=../data/gnd"+category+"0.t2 --testfeature=../data/featuresx0.t2 --out=../data/perf"+category+"1.t2"
			#call(cmd.split(" "))
		
		
			cmd = "nice python CollectCrossval.py"
			for fi in performanceFiles:
				cmd = cmd + " --result="+fi
			avResultFile = "../data/perfav-"+category+".t2"
			avResultFiles.append(avResultFile)
			cmd = cmd + " --out=" + avResultFile
			call(cmd.split(" "))

	
		cmd="nice python GenResultsTable.py --out=../data/outtable"+str(teststr).replace("'",'').replace(" ",'')+".csv"
		for avResultFile in avResultFiles:
			cmd = cmd + " --in="+avResultFile

		call(cmd.split(" "))

