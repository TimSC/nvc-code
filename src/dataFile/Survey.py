
from ReadNumsFromFile import *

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
			if float(line[i]) == -1.0:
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

def GetSurveyData():
	ratings = {}
	locations = {}
	ReadNormalisedAnnotation("../inputs/survey/mech-turk-", ratings, locations)
	ReadNormalisedAnnotation("../inputs/survey/survey31-", ratings, locations)
	ReadNormalisedAnnotation("../inputs/survey/samasource-", ratings, locations)
	return ratings,locations

