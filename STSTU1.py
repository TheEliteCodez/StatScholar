import STCORE as c
def choose():
 key=c.menu('STUDY / CONCEPTS', [(str(i+1),label)for i,label in enumerate(('SAMPLE / POPULATION','PARAMETER / STATISTIC','SAMPLING METHOD','OBSERVATIONAL / EXPERIMENT','MEASUREMENT LEVEL','SIGNIFICANCE / ERROR','DEFINITIONS','LAW OF LARGE NUMBERS','STATISTICAL CONCEPTS','RULES / FORMULAS'))])
 if key=='0':
  return
 route= (('STSTU1','population_classifier'), ('STSTU1','parameter_classifier'), ('STSTU2','sampling_menu'), ('STSTU1','experiment_classifier'), ('STSTU2','measurement_menu'), ('STSTU2','significance_menu'), ('STSTUDY','definitions_menu'), ('STSTU2','large_numbers'), ('STSTU2','statistical_concepts'), ('STRULE','rules_menu'))[int(key)-1]
 return ('solve',route[0],route[1],route[2:])
import STCORE
from STTEXT import definition_pages,study_yesno
def population_classifier():
 definition_pages('STUDY > POPULATION / SAMPLE','POPULATION: ENTIRE GROUP THE STUDY WANTS TO DESCRIBE. SAMPLE: SUBSET ACTUALLY OBSERVED. IDENTIFY THE TARGET GROUP FROM THE QUESTION; DO NOT ASSUME AN UNSTATED POPULATION.')
 key=STCORE.menu('STUDY > GROUP DESCRIBED', [('1','ENTIRE TARGET GROUP'), ('2','SUBSET ACTUALLY OBSERVED'), ('3','TARGET NOT STATED')])
 if key!='0':
  definition_pages('STUDY > ANSWER', {'1':'POPULATION','2':'SAMPLE','3':'NEED THE GROUP THE STUDY WANTS TO DESCRIBE BEFORE IDENTIFYING THE POPULATION.'}[key])
def parameter_classifier():
 entire=study_yesno('BASED ON ENTIRE POPULATION?')
 if entire is None:
  return
 definition_pages('STUDY > '+ ('PARAMETER'if entire else'STATISTIC'),'PARAMETER DESCRIBES POPULATION. STATISTIC DESCRIBES SAMPLE. THIS APPLIES TO MEANS, SDs, COUNTS AND PERCENTAGES. PERCENTAGE ALONE DOES NOT DECIDE.')
def experiment_classifier():
 yes=study_yesno('RESEARCHERS IMPOSE TREATMENT?')
 if yes is None:
  return
 definition_pages('STUDY > '+ ('EXPERIMENT'if yes else'OBSERVATIONAL'),'ASSIGNED OR IMPOSED TREATMENT MEANS EXPERIMENT. MERELY OBSERVING, MEASURING OR SURVEYING IS AN OBSERVATIONAL STUDY.')
