import sys
import getopt
sys.path.append("dataFile")
from ReadNumsFromFile import *
from numpy import *
from ShellSort import *
from TableTxtFile import *
from TableBinFile2 import *
import random

def ReadAnnototionByClip(filename):
	data = ReadDataFromFile(filename,",")
	annototarIds = data[0]
	annototarIds.pop(0)
	#print annototarIds

	data.pop(0) #Remove first line

	annotationsByClip = {}
	maxVal = None
	minVal = None
	for line in data:
		clipId = line[0]
		if clipId[0] == '"':#remove quotes
			clipId = clipId[1:]
		if clipId[-1] == '"':
			clipId = clipId[0:-1]
		line.pop(0)

		if clipId not in annotationsByClip:
			annotationsByClip[clipId] = {}

		for i in range(len(line)):
			if float(line[i]) < 0.0:
				continue
			workerId = RemoveQuotes(annototarIds[i])

			annotationsByClip[clipId][workerId] = float(line[i])
			if maxVal == None or float(line[i]) > maxVal:
				maxVal = float(line[i])
			if minVal == None or float(line[i]) < minVal:
				minVal = float(line[i])
	#print maxVal, minVal
	return annotationsByClip

def ReadNormalisedAnnotationCategory(filePrefix,category,ratings):
	data = ReadAnnototionByClip(filePrefix+category+".csv")
	if category not in ratings: ratings[category] = {}
	for clipId, scores in data.iteritems():
		if clipId not in ratings[category]: ratings[category][clipId] = {}
		for workerId, score in scores.iteritems():
			if score < 0.0:
				raise Exception ("Noramlised survey results should not be negative")
			ratings[category][clipId][workerId] = score


def ReadNormalisedAnnotation(filePrefix, ratings, locations):
	ReadNormalisedAnnotationCategory(filePrefix,"agree",ratings)
	ReadNormalisedAnnotationCategory(filePrefix,"understand",ratings)
	ReadNormalisedAnnotationCategory(filePrefix,"thinking",ratings)
	ReadNormalisedAnnotationCategory(filePrefix,"question",ratings)

	data = ReadDataFromFile(filePrefix+"location.csv",",")
	for line in data:
		if len(line) < 2: continue
		locations[RemoveQuotes(line[0])] = RemoveQuotes(line[1])

def GetClearExamples(category, targetScore, numClips, filterLocations):

	#surveyPath = "/home/ts00051/data/annotations/survey/normalised/survey31-"
	#survey = ReadAnnototionByClip(surveyPath+category+".csv")

	ratings = {}
	locations = {}
	ReadNormalisedAnnotation("../inputs/survey/mech-turk-", ratings, locations)
	#ReadNormalisedAnnotation("/home/ts00051/data/annotations/survey/normalised/mech-turk2-", ratings, locations)
	#ReadNormalisedAnnotation("/home/ts00051/data/annotations/survey/normalised/mech-turk3-", ratings, locations)
	ReadNormalisedAnnotation("../inputs/survey/survey31-", ratings, locations)
	ReadNormalisedAnnotation("../inputs/survey/samasource-", ratings, locations)

	survey = ratings[category]
	annotatorsAtLocation = []
	for workerId, location in locations.iteritems():
		if filterLocations == None or location in filterLocations:
			annotatorsAtLocation.append(workerId)
	#print annotatorsAtLocation

	clipIdList,clipIdScores = [],[]
	
	for clipId, ratings in survey.iteritems():
		scoresAtLocation = []
		for workerId, score in ratings.iteritems():
			if workerId in annotatorsAtLocation:
				scoresAtLocation.append(score)

		average = array(scoresAtLocation).mean()
		#print clipId, average
		clipIdList.append(clipId)
		clipIdScores.append(abs(average-targetScore))
	
	ShellSort(clipIdScores, clipIdList)
	#for i in range(len(clipIdScores)):
	#	print clipIdList[i], clipIdScores[i]

	return clipIdList[0:numClips]

def GetAverageScores(category, filterLocations, maxVotes):

	#surveyPath = "/home/ts00051/data/annotations/survey/normalised/survey31-"
	#survey = ReadAnnototionByClip(surveyPath+category+".csv")

	ratings = {}
	locations = {}
	ReadNormalisedAnnotation("../inputs/survey/mech-turk-", ratings, locations)
	ReadNormalisedAnnotation("../inputs/survey/mech-turk2-", ratings, locations)
	ReadNormalisedAnnotation("../inputs/survey/mech-turk3-", ratings, locations)
	ReadNormalisedAnnotation("../inputs/survey/survey31-", ratings, locations)
	ReadNormalisedAnnotation("../inputs/survey/samasource-", ratings, locations)

	#print locations

	survey = ratings[category]
	annotatorsAtLocation = []
	for workerId, location in locations.iteritems():
		if filterLocations == None or len(filterLocations) == 0 or location in filterLocations:
			annotatorsAtLocation.append(workerId)
	#print annotatorsAtLocation

	clipIdList,clipIdScores = [],[]
	
	for clipId, ratings in survey.iteritems():
		scoresAtLocation = []
		for workerId, score in ratings.iteritems():
			if workerId in annotatorsAtLocation:
				scoresAtLocation.append(score)

		if maxVotes != None:
			random.shuffle(scoresAtLocation)
			scoresAtLocation = scoresAtLocation[:maxVotes] #Get random sample of votes

		#print len(scoresAtLocation)
		average = array(scoresAtLocation).mean()
		#print clipId, average
		clipIdList.append(clipId)
		clipIdScores.append(average)
	
	ShellSort(clipIdScores, clipIdList)
	#for i in range(len(clipIdScores)):
	#	print clipIdList[i], clipIdScores[i]

	return clipIdScores, clipIdList




if __name__ == "__main__":
	try:
		options, remainder = getopt.getopt(sys.argv[1:], '', ['category=','out=','filter=','maxvotes='])

	except getopt.GetoptError:
		pass

	filt = []
	outFile = "survey-thinking.t2"
	category = "thinking"
	maxVotes = None
	for opt, arg in options:
	    #print opt, arg
	    if opt in ('--out'):
		outFile = arg
	    if opt in ('--category'):
		category = arg
	    if opt in ('--filter'):
		filt.append(arg.strip('"'))
	    if opt in ('--maxvotes'):
		maxVotes = int(arg)

	out = CreateTableTxtStr(outFile)
	#print filt
	#examples = GetClearExamples("thinking",5.0,10,["India"])
	#print examples
	#WriteClearExamplesToFile("/home/ts00051/data/annotations/survey/annotation_31_comma/thinking.csv",5.0,10,"debug.txt")
	
	clipIdScores, clipIdList = GetAverageScores(category,filt,maxVotes)
	out.PreallocateSize(0,2)
	for i in range(len(clipIdScores)):
		out.SetRow(i,[clipIdList[i],clipIdScores[i]])
	#print "Average annotation depth",numAnnot," for ",str(filt)
	

