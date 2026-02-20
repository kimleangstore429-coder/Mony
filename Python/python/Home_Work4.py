age=int(input('Entera age :\t'))
income=int(input('Enter annual income :\t'))
credit_score=int(input('Enter credit score :\t'))
if age>25 and income >50000 :
    print('Approved:High Tier Loan.')
    if  credit_score>=650 or income >30000:
        print('Approved: Standard Tier Loan')
        if age <20:
            print('Review Required: Applican Age Too Low.')
else:
    print('Denied: Eligibility criteria Not Me.')

