# analysis.py
# -----------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


######################
# ANALYSIS QUESTIONS #
######################

# Set the given parameters to obtain the specified policies through
# value iteration.

def question2():
    # Overcoming bridge crossing challenges by completely eliminating choice risk
    answerDiscount = 0.9
    answerNoise = 0.0 # Zero noise guarantees the agent won't fall off the edge randomly
    return answerDiscount, answerNoise

def question3a():
    # Close exit, risk cliff: High living risk penalty, horizon length short, no noise
    answerDiscount = 0.2
    answerNoise = 0.0
    answerLivingReward = -1.0
    return answerDiscount, answerNoise, answerLivingReward
    # If not possible, return 'NOT POSSIBLE'

def question3b():
    # Close exit, avoid cliff: Moderate discount, noise prevents border line walking
    answerDiscount = 0.3    
    answerNoise = 0.2
    answerLivingReward = -0.5
    return answerDiscount, answerNoise, answerLivingReward
    # If not possible, return 'NOT POSSIBLE'

def question3c():
    # Far exit, risk cliff: Deep discount keeps distant reward valuable, no safety buffer
    answerDiscount = 0.9
    answerNoise = 0.0
    answerLivingReward = -1.0
    return answerDiscount, answerNoise, answerLivingReward
    # If not possible, return 'NOT POSSIBLE'

def question3d():
    # Far exit, avoid cliff: High discount, noise enforces a wider safety buffer
    answerDiscount = 0.9
    answerNoise = 0.2
    answerLivingReward = -0.5
    return answerDiscount, answerNoise, answerLivingReward
    # If not possible, return 'NOT POSSIBLE'

def question3e():
    # Never terminate: Living reward becomes actively beneficial over finishing
    answerDiscount = 0.9
    answerNoise = 0.2
    answerLivingReward = 10.0
    return answerDiscount, answerNoise, answerLivingReward
    # If not possible, return 'NOT POSSIBLE'

def question8():
    # Learning optimum bridge strategy within a fixed limitation of 50 runs
    answerEpsilon = None
    answerLearningRate = None
    return 'NOT POSSIBLE' # 50 rounds are statistically inadequate for robust validation
    # If not possible, return 'NOT POSSIBLE'

if __name__ == '__main__':
    print('Answers to analysis questions:')
    import analysis
    for q in [q for q in dir(analysis) if q.startswith('question')]:
        response = getattr(analysis, q)()
        print('  Question %s:\t%s' % (q, str(response)))
