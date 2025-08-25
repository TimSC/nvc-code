
//An object oriented wrapper around OpenCV Machine Learning library

/*
Copyright (c) 2010, Tim Sheerman-Chase
All rights reserved.

#Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

    * Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.
    * Neither the name of the University of Surrey nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
*/

#include "OpencvMLearn.h"
#include <stdexcept>

int BaseModel::Train(const vector<vector<double> > &dataTrain, const vector<double> &responsesTrain)
{
	return Train(dataTrain, responsesTrain, *(const vector<bool> *)0, *(const vector<bool> *)0);
	
	//Set example sample and feature masks
	/*vector<bool> sampleMask, featureMask;
	for(unsigned int i=0;i<responsesTrain.size();i++)
	{
		sampleMask.push_back(1);
		featureMask.push_back(1);
	}
	return Train(dataTrain, responsesTrain, sampleMask, featureMask);*/

}

int BaseModel::Train(const vector<vector<double> > &dataTrain, 
                          const vector<double> &responsesTrain, 
                          const vector<bool> &sampleMask, 
                          const vector<bool> &featureMask)
{
	if(dataTrain.size()== 0) return -1;
	unsigned int cols = dataTrain[0].size();
	CvMat *data = cvCreateMat( dataTrain.size(), cols, CV_32F );
	CvMat *responses = cvCreateMat( responsesTrain.size(), 1, CV_32F );
	
	//Copy responses to opencv matrix
	for( unsigned int i = 0; i < responsesTrain.size(); i++ )
	{
		float* dr = responses->data.fl + i;
		*dr = responsesTrain[i];
	}
	
	//Copy features
	for( unsigned int i = 0; i < dataTrain.size(); i++ )
	{
		float* ddata = data->data.fl + cols*i;
	
		for(unsigned int j = 0; j < cols; j++ )
		{
			ddata[j] = dataTrain[i][j];
		}
	}

	//Copy feature mask
	CvMat *featureIdx = 0;
	if(&featureMask) //Avoid null pointer in references
	{
		featureIdx = cvCreateMat( featureMask.size(), 1, CV_8UC1 );
		//CvMat mat;
		//cvGetCols( featureIdx, &mat, 0, featureMask.size() );
		for( unsigned int i = 0; i < featureMask.size(); i++ )
		{
			cvmSet(featureIdx,0,i,featureMask[i]);
			//cvSet( &mat, cvRealScalar(featureMask[i]) );
		}
	}

	//Copy samples mask
	CvMat *sampleIdx = 0;
	if(&sampleMask) //Avoid null pointer in references
	{
		sampleIdx = cvCreateMat( sampleMask.size(), 1, CV_8UC1 );
		//CvMat mat;
		//cvGetCols( sampleIdx, &mat, 0, sampleMask.size() );
		for( unsigned int i = 0; i < featureMask.size(); i++ )
		{
			cvmSet(sampleIdx,0,i,sampleMask[i]);
			//cvSet( &mat, cvRealScalar(sampleMask[i]) );
		}
	}

	int ret = Train(data, responses, sampleIdx, featureIdx);
	cvReleaseMat( &data );
	cvReleaseMat( &responses );
	cvReleaseMat( &featureIdx );
	cvReleaseMat( &sampleIdx );
	return ret;
}

vector<double> BaseModel::Predict(vector<vector<double> > &dataTest)
{	
	if(dataTest.size()== 0)
	{
		vector<double> empty;
		return empty;
	}
	unsigned int cols = dataTest[0].size();
	CvMat *data = cvCreateMat( dataTest.size(), cols, CV_32F );

	for( unsigned int i = 0; i < dataTest.size(); i++ )
	{
		float* ddata = data->data.fl + cols*i;
		
		for(unsigned int j = 0; j < cols; j++ )
		{
			ddata[j] = dataTest[i][j];
		}
	}

	vector<double> ret = Predict(data);
	cvReleaseMat( &data );
	return ret;
}

//**********************************************************************
//Python Interface Code

int BaseModel::PyTrain(boost::python::list data, boost::python::list responses)
{
	boost::python::list empty;
	return BaseModel::PyTrainExtra(data,responses,empty,empty);
}

#ifdef ENABLE_PYTHON_INTERFACE
int BaseModel::PyTrainExtra(boost::python::list dataTrain, boost::python::list responsesTrain,
		boost::python::list sampleMask, boost::python::list featureMask)
{
	if(len(dataTrain)== 0) return -1;
	unsigned int cols = len(dataTrain[0]);
	CvMat *data = cvCreateMat( len(dataTrain), cols, CV_32F );
	CvMat *responses = cvCreateMat( len(responsesTrain), 1, CV_32F );
	
	//Copy responses to opencv matrix
	for(int i = 0; i < len(responsesTrain); i++ )
	{
		float* dr = responses->data.fl + i;
		*dr = extract<float>(responsesTrain[i]);
	}
	
	//Copy features
	for(int i = 0; i < len(dataTrain); i++ )
	{
		float* ddata = data->data.fl + cols*i;
	
		for(unsigned int j = 0; j < cols; j++ )
		{
			ddata[j] = extract<float>(dataTrain[i][j]);
		}
	}

	//Copy feature mask
	CvMat *featureIdx = 0;
	if(len(featureMask)) //Avoid null pointer in references
	{
		featureIdx = cvCreateMat( len(featureMask), 1, CV_8UC1 );
		//CvMat mat;
		//cvGetCols( featureIdx, &mat, 0, len(featureMask) );
		for(int i = 0; i < len(featureMask); i++ )
		{
			cvmSet(featureIdx,0,i,extract<int>(featureMask[i]));
			//cvSet( &mat, cvRealScalar(featureMask[i]) );
		}
	}

	//Copy samples mask
	CvMat *sampleIdx = 0;
	if(len(sampleMask)) //Avoid null pointer in references
	{
		sampleIdx = cvCreateMat( len(sampleMask), 1, CV_8UC1 );
		//CvMat mat;
		//cvGetCols( sampleIdx, &mat, 0, len(sampleMask) );
		for(int i = 0; i < len(featureMask); i++ )
		{
			cvmSet(sampleIdx,0,i,extract<int>(sampleMask[i]));
			//cvSet( &mat, cvRealScalar(sampleMask[i]) );
		}
	}

	int ret = Train(data, responses, sampleIdx, featureIdx);
	cvReleaseMat( &data );
	cvReleaseMat( &responses );
	cvReleaseMat( &featureIdx );
	cvReleaseMat( &sampleIdx );
	return ret;

}

boost::python::list BaseModel::PyPredict(boost::python::list dataTest)
{
	boost::python::list out;
	if(len(dataTest)== 0)
	{
		return out;
	}
	unsigned int cols = len(dataTest[0]);
	CvMat *data = cvCreateMat( len(dataTest), cols, CV_32F );

	for(int i = 0; i < len(dataTest); i++ )
	{
		float* ddata = data->data.fl + cols*i;
		
		for(unsigned int j = 0; j < cols; j++ )
		{
			ddata[j] = extract<float>(dataTest[i][j]);
		}
	}

	vector<double> ret = Predict(data);
	for (unsigned int i=0;i<ret.size();i++)
	{
		out.append(ret[i]);
	}

	cvReleaseMat( &data );
	return out;
}

BOOST_PYTHON_MODULE(opencvml)
{
	class_<BaseModel , boost::noncopyable>("BaseModel", no_init)
		.def("Save", &BaseModel::Save)
		.def("Load", &BaseModel::Load)
		.def("Train", &BaseModel::PyTrain)
		.def("Predict", &BaseModel::PyPredict)
	;

	class_<Boost, bases<BaseModel> >("Boost")
		.def_readwrite("boostAlg", &Boost::boostAlg)
		.def_readwrite("classCount", &Boost::classCount)
		.def_readwrite("inputIsCategorial", &Boost::inputIsCategorial)
		.def_readwrite("numWeak", &Boost::numWeak)
		.def_readwrite("weightTrimRate", &Boost::weightTrimRate)
		.def_readwrite("maxDepth", &Boost::maxDepth)
		.def_readwrite("useSurrogates", &Boost::useSurrogates)
	;

	class_<RandomTree, bases<BaseModel> >("RandomTree")
		.def("GetNumberOfTrees",&RandomTree::GetNumberOfTrees)

		.def_readwrite("regressionMode", &RandomTree::regressionMode)
		.def_readwrite("maxDepth", &RandomTree::maxDepth)
		.def_readwrite("minSampleCount", &RandomTree::minSampleCount)
		.def_readwrite("regressionAccuracy", &RandomTree::regressionAccuracy)
		.def_readwrite("useSurrogates", &RandomTree::useSurrogates)
		.def_readwrite("maxCategories", &RandomTree::maxCategories)
		//.def_readwrite("priors", &RandomTree::priors)
		.def_readwrite("calcVarImportance", &RandomTree::calcVarImportance)
		.def_readwrite("nactiveVars", &RandomTree::nactiveVars)
		.def_readwrite("maxTreeCount", &RandomTree::maxTreeCount)
		.def_readwrite("forestAccuracy", &RandomTree::forestAccuracy)
		.def_readwrite("termcritType", &RandomTree::termcritType)
	;

	class_<MultiLayerPerceptron, bases<BaseModel> >("MultiLayerPerceptron")
		.def_readwrite("classCount", &MultiLayerPerceptron::class_count)
		.def_readwrite("learnMode", &MultiLayerPerceptron::learnMode)
		.def_readwrite("param1", &MultiLayerPerceptron::param1)
		.def_readwrite("activFunc", &MultiLayerPerceptron::activFunc)
	;

	class_<Svm, bases<BaseModel> >("Svm")
		.def_readwrite("svmAlg", &Svm::svmAlg)
		.def_readwrite("degree", &Svm::degree)
		.def_readwrite("gamma", &Svm::gamma)
		.def_readwrite("coef0", &Svm::coef0)
		.def_readwrite("C", &Svm::C)
		.def_readwrite("nu", &Svm::nu)
		.def_readwrite("p", &Svm::p)
	;

	enum_<PySvmAlg>("SvmAlg")
		.value("C_SVC", C_SVC)
		.value("NU_SVC", NU_SVC)
		.value("ONE_CLASS", ONE_CLASS)
		.value("EPS_SVR", EPS_SVR)
		.value("NU_SVR", NU_SVR)
	;

	enum_<PySvmKernel>("SvmKernel")
		.value("LINEAR", LINEAR)
		.value("POLY", POLY)
		.value("RBF", RBF)
		.value("SIGMOID", SIGMOID)
	;

	enum_<PyBoostAlg>("BoostAlg")
		.value("DISCRETE", DISCRETE)
		.value("REAL", REAL)
		.value("LOGIT", LOGIT)
		.value("GENTLE", GENTLE)
	;

}

#endif //ENABLE_PYTHON_INTERFACE

//***********************************************************************

int Boost::Train(CvMat* data, CvMat* responses, 
		CvMat *sampleMask, CvMat *featureMask)
{
	int ntrain_samples = data->rows;
	int var_count = data->cols;

	CvMat* new_data = cvCreateMat( ntrain_samples*classCount, var_count + 1, CV_32F );
	CvMat* new_responses = cvCreateMat( ntrain_samples*classCount, 1, CV_32S );

	// 1. unroll the database type mask
	//printf( "Unrolling the database...\n");
	for(int i = 0; i < ntrain_samples; i++ )
	{
	    float* data_row = (float*)(data->data.ptr + data->step*i);
	    for(int j = 0; j < classCount; j++ )
	    {
	        float* new_data_row = (float*)(new_data->data.ptr +
	                        new_data->step*(i*classCount+j));
	        for(int k = 0; k < var_count; k++ )
	            new_data_row[k] = data_row[k];
	        new_data_row[var_count] = (float)j;
	        new_responses->data.i[i*classCount + j] = responses->data.fl[i] == j;
	    }
	}

	// 2. create type mask
	CvMat* var_type = cvCreateMat( var_count + 2, 1, CV_8U );
	if(inputIsCategorial)
		cvSet( var_type, cvScalarAll(CV_VAR_CATEGORICAL) );
	else
		cvSet( var_type, cvScalarAll(CV_VAR_ORDERED) );
	// the last indicator variable, as well
	// as the new (binary) response are categorical
	cvSetReal1D( var_type, var_count, CV_VAR_CATEGORICAL );
	cvSetReal1D( var_type, var_count+1, CV_VAR_CATEGORICAL );

	// 3. train classifier
	boost.train( new_data, CV_ROW_SAMPLE, new_responses, featureMask, sampleMask, var_type, 0,
	    CvBoostParams(boostAlg, numWeak, weightTrimRate, maxDepth, useSurrogates, 0 ));
	cvReleaseMat( &new_data );
	cvReleaseMat( &new_responses );
	cvReleaseMat( &var_type );

	return 1;
}

// compute predictions
vector<double> Boost::Predict(CvMat* data)
{
	vector<double> out;
	int nsamples_all = data->rows;
	int var_count = data->cols;
	CvMat* temp_sample = cvCreateMat( 1, var_count + 1, CV_32F );
	CvMat* weak_responses = cvCreateMat( 1, boost.get_weak_predictors()->total, CV_32F ); 

	for(int i = 0; i < nsamples_all; i++ )
	{
		int best_class = 0;
		double max_sum = -DBL_MAX;
		CvMat sample;
		cvGetRow( data, &sample, i );
		for(int k = 0; k < var_count; k++ )
		    temp_sample->data.fl[k] = sample.data.fl[k];

		for(int j = 0; j < classCount; j++ )
		{
		    temp_sample->data.fl[var_count] = (float)j;
		    boost.predict( temp_sample, 0, weak_responses );
		    double sum = cvSum( weak_responses ).val[0];
		    //printf("%i %i %f\n",i,j,sum);
		    if( max_sum < sum )
		    {
			max_sum = sum;
			best_class = j;
		    }
		}
		out.push_back(best_class);
	}

	cvReleaseMat( &temp_sample );
	cvReleaseMat( &weak_responses );
	return out;
}

//*********************************************************************

int RandomTree::Train(CvMat* dataTrain, CvMat* responsesTrain, 
		CvMat *sampleMask, CvMat *featureMask)
{
	// 1. create type mask
	CvMat* var_type = cvCreateMat( dataTrain->cols + 1, 1, CV_8U );
	cvSet( var_type, cvScalarAll(CV_VAR_ORDERED) );
	if(regressionMode == 0)
		cvSetReal1D( var_type, dataTrain->cols, CV_VAR_CATEGORICAL );
	if(regressionMode == 1)
		cvSetReal1D( var_type, dataTrain->cols, CV_VAR_ORDERED );

	// 2. train classifier
	rtree.train( dataTrain, CV_ROW_SAMPLE, responsesTrain, featureMask, sampleMask, var_type, 0,
	    CvRTParams(maxDepth,minSampleCount,regressionAccuracy,useSurrogates,
		maxCategories,priors,calcVarImportance,
		nactiveVars,maxTreeCount,termcritType,termcritType));
	cvReleaseMat( &var_type );
	return 1;
}

vector<double> RandomTree::Predict(CvMat* dataTest)
{
	vector<double> out;
	for(int i = 0; i < dataTest->rows; i++ )
	{
		double r;
		CvMat sample;
		cvGetRow( dataTest, &sample, i );

		r = rtree.predict( &sample );
		//cout << r << endl;
		out.push_back(r);
	}
	return out;
}

	//This code might be useful later for getting internal info on the trees...
    // Print variable importance
    //CvMat* var_importance = 0;
    /*var_importance = (CvMat*)forest.get_var_importance();
    if( var_importance )
    {
        double rt_imp_sum = cvSum( var_importance ).val[0];
        printf("var#\timportance (in %%):\n");
        for( i = 0; i < var_importance->cols; i++ )
            printf( "%-2d\t%-4.1f\n", i,
            100.f*var_importance->data.fl[i]/rt_imp_sum);
    }*/

    //Print some proximitites
   /* printf( "Proximities between some samples corresponding to the letter 'T':\n" );
    {
        CvMat sample1, sample2;
        const int pairs[][2] = {{0,103}, {0,106}, {106,103}, {-1,-1}};

        for( i = 0; pairs[i][0] >= 0; i++ )
        {
            cvGetRow( data, &sample1, pairs[i][0] );
            cvGetRow( data, &sample2, pairs[i][1] );
            printf( "proximity(%d,%d) = %.1f%%\n", pairs[i][0], pairs[i][1],
                forest->get_proximity( &sample1, &sample2 )*100. );
        }
    }*/

//********************************************************************

int MultiLayerPerceptron::Train(CvMat* data, CvMat* responses, 
		CvMat *sampleMask, CvMat *featureMask)
{
	if(featureMask)
		throw invalid_argument("Feature mask not supported for MLP");

	//int nsamples_all = data->rows;
	int ntrain_samples = data->rows;
	CvMat* new_responses = cvCreateMat( ntrain_samples, class_count, CV_32F );
	CvMat train_data;
		
	// 1. unroll the responses
	//printf( "Unrolling the responses...\n");
	for(int i = 0; i < ntrain_samples; i++ )
	{
	    int cls_label = cvRound(responses->data.fl[i]) - 'A';
	    float* bit_vec = (float*)(new_responses->data.ptr + i*new_responses->step);
	    for(int j = 0; j < class_count; j++ )
	        bit_vec[j] = 0.f;
	    bit_vec[cls_label] = 1.f;
	}
	cvGetRows( data, &train_data, 0, ntrain_samples );

	// 2. train classifier
	int layer_sz[] = { data->cols, 100, 100, class_count };
	CvTermCriteria termCrit = cvTermCriteria(CV_TERMCRIT_ITER,300,0.01);
	int numCols = (int)(sizeof(layer_sz)/sizeof(layer_sz[0]));
	CvMat layer_sizes = cvMat( 1, numCols, CV_32S, layer_sz );
	mlp.create( &layer_sizes, activFunc );
	mlp.train( &train_data, new_responses, 0, sampleMask,CvANN_MLP_TrainParams(termCrit,learnMode,param1));

	cvReleaseMat( &new_responses );

	return 1;
}

vector<double> MultiLayerPerceptron::Predict(CvMat* data)
{
	vector<double> out;
	int nsamples_all = data->rows;
	CvMat* mlp_response = cvCreateMat( 1, class_count, CV_32F );

	// compute prediction error on train and test data
	for(int i = 0; i < nsamples_all; i++ )
	{
		int best_class;
		CvMat sample;
		cvGetRow( data, &sample, i );
		CvPoint max_loc = {0,0};
		mlp.predict( &sample, mlp_response );
		cvMinMaxLoc( mlp_response, 0, 0, 0, &max_loc, 0 );
		best_class = max_loc.x + 'A';
		out.push_back(best_class);
	}
	cvReleaseMat( &mlp_response );
	return out;
}

//****************************************************************

int Svm::Train(CvMat* dataTrain, CvMat* responsesTrain, 
		CvMat *sampleMask, CvMat *featureMask)
{
	double gammaScale = gamma / dataTrain->cols;

	// 2. train classifier
	CvTermCriteria term_crit=cvTermCriteria( CV_TERMCRIT_ITER+CV_TERMCRIT_EPS, 100, FLT_EPSILON );
	CvSVMParams params = CvSVMParams(svmAlg,kernel,degree,gammaScale,coef0,C, nu, p,0,term_crit);
	svm.train( dataTrain, responsesTrain, featureMask, sampleMask, 
		params);
	return 1;
}

vector<double> Svm::Predict(CvMat* dataTest)
{
	vector<double> out;
	for(int i = 0; i < dataTest->rows; i++ )
	{
		double r;
		CvMat sample;
		cvGetRow( dataTest, &sample, i );

		r = svm.predict( &sample );
		//cout << r << endl;
		out.push_back(r);
	}
	return out;
}


