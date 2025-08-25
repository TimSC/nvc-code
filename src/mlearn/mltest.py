
#Copyright (c) 2010, Tim Sheerman-Chase
#All rights reserved.
#
#Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:
#
#    * Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.
#    * Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.
#    * Neither the name of the University of Surrey nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.
#
#THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

import opencvml
import random

def GenerateExampleDataCat( var_count, numSamples):
	data = []
	responses = []
	numClasses = 4
	noiseLevel = 4
	for i in range(numSamples):
		responses.append(random.randint(0,numClasses-1));

		data.append([])
		for j in range(var_count):
			data[i].append(responses[i]);

			#Add some noise to signal
			if random.randint(0,9) > noiseLevel: data[i][j] = random.randint(0,numClasses-1);			
	return data, responses

def TestClassiferPerformance(model, trainData, trainResponses, testData, testResponses):
	model.Train(trainData, trainResponses)
	predict = model.Predict(testData)
	#print predict

	match = 0
	for i in range(len(predict)):
		match = match + (int(round(predict[i])) == int(round(testResponses[i])))
	print "Classification performance:",float(match)/ float(len(predict))

trainData, trainResponses = GenerateExampleDataCat(16,800)
testData, testResponses = GenerateExampleDataCat(16,200)

print "Adaboost"
model = opencvml.Boost()
model.boostAlg = opencvml.BoostAlg.DISCRETE
TestClassiferPerformance(model, trainData, trainResponses, testData, testResponses)

print "Real Boost"
model = opencvml.Boost()
model.boostAlg = opencvml.BoostAlg.REAL
TestClassiferPerformance(model, trainData, trainResponses, testData, testResponses)

print "Logit Boost"
model = opencvml.Boost()
model.boostAlg = opencvml.BoostAlg.LOGIT
TestClassiferPerformance(model, trainData, trainResponses, testData, testResponses)

print "Gentle Boost"
model = opencvml.Boost()
model.boostAlg = opencvml.BoostAlg.GENTLE
TestClassiferPerformance(model, trainData, trainResponses, testData, testResponses)

print "C-SVC"
model = opencvml.Svm()
model.svmAlg = opencvml.SvmAlg.C_SVC
TestClassiferPerformance(model, trainData, trainResponses, testData, testResponses)

print "NU-SVC"
model = opencvml.Svm()
model.svmAlg = opencvml.SvmAlg.NU_SVC
TestClassiferPerformance(model, trainData, trainResponses, testData, testResponses)

print "RandomTree"
model = opencvml.RandomTree()
TestClassiferPerformance(model, trainData, trainResponses, testData, testResponses)


