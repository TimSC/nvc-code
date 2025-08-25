
//Test routines for wrapper to OpenCV machine learning

/*
Copyright (c) 2010, Tim Sheerman-Chase
All rights reserved.

#Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

    * Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.
    * Neither the name of the University of Surrey nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
*/

#include <stdio.h>
#include <iostream>
#include <vector>
#include <stdexcept>
using namespace std;
#include <boost/shared_ptr.hpp>
#include "OpencvMLearn.h"

#define USE_CATEGORY_LABELS
#define NOISE_LEVEL 4

//STL Vector style example data
//Discrete features, discrete labels
static int GenerateExampleDataCat( int var_count, int numSamples,
                     vector<vector<double> > &data, vector<double> &responses );
//Continuous features, continuous labels
static int GenerateExampleDataReg( int var_count, int numSamples,
                     vector<vector<double> > &data, vector<double> &responses );
//Discrete features, continuous labels
static int GenerateExampleDataCatReg( int var_count, int numSamples,
                     vector<vector<double> > &data, vector<double> &responses );

//OpenCV style example data
//#define FUNC_RANDOM_CV_MATRIX //Normally we don't want to compile this
#ifdef FUNC_RANDOM_CV_MATRIX
static int GenerateExampleDataCat( int var_count, int numSamples,
                     CvMat** data, CvMat** responses );
static int GenerateExampleDataReg( int var_count, int numSamples,
                     CvMat** data, CvMat** responses );
#endif

//******************************************************************

void TestClassifier(boost::shared_ptr<BaseModel> model, 
	vector<vector<double> > dataTrain, vector<double> responsesTrain,
	vector<vector<double> > dataTest, vector<double> responsesTestV);
void TestRegression(boost::shared_ptr<BaseModel> model, 
	vector<vector<double> > dataTrain, vector<double> responsesTrain,
	vector<vector<double> > dataTest, vector<double> responsesTestV);
template <class T,class U> T Correlation(vector<T> &x, vector<U> &y);

int main( int argc, char *argv[] )
{
	cout << "Classification Methods" << endl;
	cout << "============== =======" << endl;

	vector<vector<double> > dataTrainCat; vector<double> responsesTrainCat;
	vector<vector<double> > dataTestCat; vector<double> responsesTestCat;
	GenerateExampleDataCat(16, 800,dataTrainCat, responsesTrainCat);
	GenerateExampleDataCat(16, 200,dataTestCat, responsesTestCat);

	{
	cout << "Adaboost" << endl;
	boost::shared_ptr<class Boost> boost(new class Boost);
	boost->boostAlg = CvBoost::DISCRETE;
	TestClassifier(boost, dataTrainCat, responsesTrainCat, dataTestCat, responsesTestCat);
	}

	{
	cout << "Real Boost" << endl;
	boost::shared_ptr<class Boost> boost(new class Boost);
	boost->boostAlg = CvBoost::REAL;
	TestClassifier(boost, dataTrainCat, responsesTrainCat, dataTestCat, responsesTestCat);
	}

	{
	cout << "Logit Boost" << endl;
	boost::shared_ptr<class Boost> boost(new class Boost);
	boost->boostAlg = CvBoost::LOGIT;
	TestClassifier(boost, dataTrainCat, responsesTrainCat, dataTestCat, responsesTestCat);
	}

	{
	cout << "Gentle Boost" << endl;
	boost::shared_ptr<class Boost> boost(new class Boost);
	boost->boostAlg = CvBoost::GENTLE;
	TestClassifier(boost, dataTrainCat, responsesTrainCat, dataTestCat, responsesTestCat);
	}

	{
	cout << "C-SVC" << endl;
	boost::shared_ptr<class Svm> svm(new class Svm);
	svm->svmAlg = CvSVM::C_SVC;
	TestClassifier(svm, dataTrainCat, responsesTrainCat, dataTestCat, responsesTestCat);
	}

	{
	cout << "Nu-SVC" << endl;
	boost::shared_ptr<class Svm> svm(new class Svm);
	svm->svmAlg = CvSVM::NU_SVC;
	TestClassifier(svm, dataTrainCat, responsesTrainCat, dataTestCat, responsesTestCat);
	}

	{
	cout << "Random Trees" << endl;
	boost::shared_ptr<class RandomTreeCla> randomTree(new class RandomTreeCla);
	TestClassifier(randomTree, dataTrainCat, responsesTrainCat, dataTestCat, responsesTestCat);
	}

	{
	cout << "Multi-Layer Perceptron" << endl;
	boost::shared_ptr<class MultiLayerPerceptron> mlp(new class MultiLayerPerceptron);
	//TestClassifier(mlp, dataTrainCat, responsesTrainCat, dataTestCat, responsesTestCat);
	cout << "Disabled" << endl;
	}

	cout << "Regression Methods" << endl;
	cout << "========== =======" << endl;

	vector<vector<double> > dataTrainReg; vector<double> responsesTrainReg;
	vector<vector<double> > dataTestReg; vector<double> responsesTestReg;
	GenerateExampleDataReg(16, 800,dataTrainReg, responsesTrainReg);
	GenerateExampleDataReg(16, 200,dataTestReg, responsesTestReg);

	{
	cout << "Random Trees" << endl;
	boost::shared_ptr<class RandomTreeReg> randomTree(new class RandomTreeReg);
	TestRegression(randomTree, dataTrainReg, responsesTrainReg, dataTestReg, responsesTestReg);
	}

	try{
	cout << "EPS SVR" << endl;
	boost::shared_ptr<class Svm> svm(new class Svm);
	svm->svmAlg = CvSVM::EPS_SVR;
	//TestRegression(svm, dataTrainReg, responsesTrainReg, dataTestReg, responsesTestReg);
	cout << "Disabled" << endl;
	}
	catch(...){cout << "Failed!" << endl;}
	
	try{
	cout << "NU SVR" << endl;
	boost::shared_ptr<class Svm> svm(new class Svm);
	svm->svmAlg = CvSVM::NU_SVR;
	//TestRegression(svm, dataTrainReg, responsesTrainReg, dataTestReg, responsesTestReg);
	cout << "Disabled" << endl;
	}
	catch(...){cout << "Failed!" << endl;}

	return 0; //Stop here, don't do more tests

	cout << "More Tests (Highly Experimental)" << endl;
	cout << "==== ===== ======= =============" << endl;	

	vector<vector<double> > dataTrainCR; vector<double> responsesTrainCR;
	vector<vector<double> > dataTestCR; vector<double> responsesTestCR;
	GenerateExampleDataCatReg(16, 800,dataTrainCR, responsesTrainCR);
	GenerateExampleDataCatReg(16, 200,dataTestCR, responsesTestCR);

	try{
	cout << "EPS SVR" << endl;
	boost::shared_ptr<class Svm> svm(new class Svm);
	svm->svmAlg = CvSVM::EPS_SVR;
	//TestRegression(svm, dataTrainCR, responsesTrainCR, dataTestCR, responsesTestCR);
	cout << "Disabled" << endl;
	}
	catch(...){cout << "Failed!" << endl;}
	
	try{
	cout << "NU SVR" << endl;
	boost::shared_ptr<class Svm> svm(new class Svm);
	svm->svmAlg = CvSVM::NU_SVR;
	//TestRegression(svm, dataTrainReg, responsesTrainReg, dataTestReg, responsesTestReg);
	//cout << "Disabled" << endl;
	}
	catch(...){cout << "Failed!" << endl;}	

	return 0;
}
//***********************************************************************

void TestClassifier(boost::shared_ptr<BaseModel> model, 
	vector<vector<double> > dataTrain, vector<double> responsesTrain,
	vector<vector<double> > dataTest, vector<double> responsesTestV)
{
	//Train model
	model->Train(dataTrain, responsesTrain);

	//Predict labels for test data
	vector<double> predict = model->Predict(dataTest);

	//Class performance
	double test_hr = 0.0;
	for(unsigned int i=0;i<predict.size();i++)
	{
		double r = predict[i];
		//cout << r << "\t" << responsesTestV[i]<<endl;
		r = fabs((double)r - responsesTestV[i]) <= FLT_EPSILON ? 1 : 0;
			test_hr += r;
	}
	test_hr /= (double)(dataTest.size());
	printf( "Recognition rate: test = %.1f%%\n",
		test_hr*100. );
}

void TestRegression(boost::shared_ptr<BaseModel> model, 
	vector<vector<double> > dataTrain, vector<double> responsesTrain,
	vector<vector<double> > dataTest, vector<double> responsesTestV)
{
	//Train model
	model->Train(dataTrain, responsesTrain);

	//Predict labels for test data
	vector<double> predict = model->Predict(dataTest);

	//Regression performance
	vector<double> predictLabelTest,trueLabelTest;
		
	for(unsigned int i=0;i<predict.size();i++)
	{
		predictLabelTest.push_back(predict[i]);
		trueLabelTest.push_back(responsesTestV[i]);	
	}
	
	cout << "Test correlation\t" << Correlation(predictLabelTest,trueLabelTest) << endl;
}

//************************************************************************
// Generate random test data with noise

#ifdef FUNC_RANDOM_CV_MATRIX
static int GenerateExampleDataCat( int var_count, int numSamples,
                     CvMat** data, CvMat** responses )
{
	*data = cvCreateMat( numSamples, var_count, CV_32F );
	*responses = cvCreateMat( numSamples, 1, CV_32F );

	for( int i = 0; i < numSamples; i++ )
	{
		float* dr = responses[0]->data.fl + i;
		*dr = rand()%NUM_CLASSES;

		float* ddata = data[0]->data.fl + var_count*i;
		for( int j = 0; j < var_count; j++ )
		{
			ddata[j] = *dr;
			//Add some noise
			if(rand()%10 > NOISE_LEVEL) ddata[j] = rand()%NUM_CLASSES;
		}
	}	
	return 1;
}

static int GenerateExampleDataReg( int var_count, int numSamples,
                     CvMat** data, CvMat** responses )
{
	*data = cvCreateMat( numSamples, var_count, CV_32F );
	*responses = cvCreateMat( numSamples, 1, CV_32F );

	for( int i = 0; i < numSamples; i++ )
	{
		float* dr = responses[0]->data.fl + i;
		*dr = ((double)(rand()%110) - 50.0) / 100.0;

		float* ddata = data[0]->data.fl + var_count*i;
		
		for( int j = 0; j < var_count; j++ )
		{
			ddata[j] = *dr;
			//Add some noise
			if(rand()%10 > NOISE_LEVEL) ddata[j] += ((double)(rand()%110) - 50.0) / 10.0;
			else ddata[j] += ((double)(rand()%110) - 50.0) / 100.0;
		}
	}	
	return 1;
}
#endif

static int GenerateExampleDataCat( int var_count, int numSamples,
                     vector<vector<double> > &data, vector<double> &responses )
{
	for( int i = 0; i < numSamples; i++ )
	{
		responses.push_back(rand()%NUM_CLASSES);
		while (i >= (int)data.size())
		{
			vector<double> empty;
			data.push_back(empty);
		}

		for(int j = 0; j < var_count; j++ )
		{
			data[i].push_back(responses[i]);

			//Add some noise to signal
			if(rand()%10 > NOISE_LEVEL) data[i][j] = rand()%NUM_CLASSES;			
		}
	}	
	return 1;
}

static int GenerateExampleDataReg( int var_count, int numSamples,
                     vector<vector<double> > &data, vector<double> &responses )
{
	for( int i = 0; i < numSamples; i++ )
	{
		responses.push_back(((double)(rand()%110) - 50.0) / 100.0);
		while (i >= (int)data.size())
		{
			vector<double> empty;
			data.push_back(empty);
		}

		for(int j = 0; j < var_count; j++ )
		{
			data[i].push_back(responses[i]);

			//Add some noise to signal
			if(rand()%10 > NOISE_LEVEL) data[i][j] += ((double)(rand()%110) - 50.0) / 10.0;
			else data[i][j] += ((double)(rand()%110) - 50.0) / 100.0;
		}
	}	
	return 1;
}

static int GenerateExampleDataCatReg( int var_count, int numSamples,
                     vector<vector<double> > &data, vector<double> &responses )
{
	for( int i = 0; i < numSamples; i++ )
	{
		responses.push_back(rand()%NUM_CLASSES);
		while (i >= (int)data.size())
		{
			vector<double> empty;
			data.push_back(empty);
		}

		for(int j = 0; j < var_count; j++ )
		{
			data[i].push_back(responses[i]);

			//Add some noise to signal
			if(rand()%10 > NOISE_LEVEL) data[i][j] += ((double)(rand()%110) - 50.0) / 10.0;
			else data[i][j] += ((double)(rand()%110) - 50.0) / 100.0;		
		}
	}	
	return 1;
}

//******************************************************

template <class T> T Mean(vector<T> &a)
{
	if(a.size() == 0) throw runtime_error("Mean of zero length list not defined");

	T meanTotal = (T)0.0;
	for(unsigned int i=0;i<a.size();i++)
	{
		meanTotal += a[i];
	}

	return meanTotal / (T)a.size();
}

template <class T,class U> T Correlation(vector<T> &x, vector<U> &y)
{
	if(x.size()!=y.size()){cout << "x.size=" << x.size() << endl;
		cout << "y.size="<< y.size() << endl; throw runtime_error("Lists must be of equal length");};

	vector<T> xy = x;
	vector<T> x2 = x;
	vector<U> y2 = y;
	for(unsigned int i=0;i<x.size();i++)
	{
		xy[i] *= y[i];
		x2[i] *= x[i];
		y2[i] *= y[i];
	}

	T meanX = Mean(x);
	U meanY = Mean(y);
	T meanX2 = Mean(x2);
	T meanXY = Mean(xy);
	U meanY2 = Mean(y2);

	return (meanXY - meanX * meanY) / (pow(meanX2 - meanX * meanX,0.5) * pow(meanY2 - meanY * meanY,0.5));
}

