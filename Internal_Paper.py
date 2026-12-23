# -*- coding: utf-8 -*-
"""
Created on Sat Dec  5 23:18:01 2026

@author: DELL
"""

class LoanApplicant:
    def __init__(self,name,monthly_income,credit_score,existing_emi,loan_amount):
        self.__name = name
        self.__monthly_income = monthly_income
        self.__credit_score = credit_score
        self.__existing_emi = existing_emi
        self.__loan_amount = loan_amount
        
    def calculate_ratio(self):
        ratio = (self.__existing_emi / self.__monthly_income)*100
        return ratio
    
    def check_eligibility(self):
        ratio = self.calculate_ratio()
        
        if self.__credit_score >= 700 and ratio < 40 and self.__monthly_income >= 25000:
            return "Eligible"
        else:
            return "Not Eligible"
        
    def print_report(self):
        ratio = self.calculate_ratio()
        status = self.check_eligibility()
        
        print("Loan ELigibility Report")
        print("Applicant:",self.__name)
        print("Credit Score:",self.__credit_score)
        print("EMI-to-Income Ratio: ", round(ratio,1), "%")
        print("Eligibility Status: ",status)
        
        if status == "Eligible":
            print("Meet Requirement")
        else:
            print("Not Met")
            
name = input("ENter name:")
income = float(input("Enter income:"))
score = int(input("Enter credit score: "))
emi = float(input("ENter existing EMI: "))
loan = float(input("Enter loan amount: "))

person = LoanApplicant(name, income, score, emi, loan)
person.print_report()