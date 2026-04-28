-- Healthcare Analytics Queries
-- Focus: Patient Demographics, Cost Analysis, and Hospital Performance

-- 1. Patient Condition Distribution
-- Helps identify the most common health issues in the hospital system
SELECT 
    Condition, 
    COUNT(*) as TotalPatients,
    ROUND(AVG(BillingAmount), 2) as AvgCost
FROM healthcare_data
GROUP BY Condition
ORDER BY TotalPatients DESC;

-- 2. Average Billing Amount by Insurance Provider
-- Analyzes which insurance company handles the most high-value claims
SELECT 
    Insurance, 
    COUNT(*) as PatientCount,
    SUM(BillingAmount) as TotalRevenue,
    ROUND(AVG(BillingAmount), 2) as AvgClaim
FROM healthcare_data
GROUP BY Insurance
ORDER BY TotalRevenue DESC;

-- 3. Hospital Capacity and Performance
-- Which hospital handles the most patients and generates the most revenue
SELECT 
    Hospital, 
    COUNT(PatientID) as PatientsTreated,
    COUNT(DISTINCT Doctor) as DoctorsStaffed,
    ROUND(SUM(BillingAmount), 2) as TotalBilling
FROM healthcare_data
GROUP BY Hospital
ORDER BY TotalBilling DESC;

-- 4. Age Group Analysis
-- Categorizing patients into age brackets for demographic insights
SELECT 
    CASE 
        WHEN Age < 18 THEN 'Pediatric (0-17)'
        WHEN Age BETWEEN 18 AND 60 THEN 'Adult (18-60)'
        ELSE 'Senior (61+)'
    END as AgeGroup,
    COUNT(*) as PatientCount,
    ROUND(AVG(BillingAmount), 2) as AvgBilling
FROM healthcare_data
GROUP BY AgeGroup;

-- 5. Abnormal Test Result Correlation
-- Identifying which conditions have the highest frequency of abnormal test results
SELECT 
    Condition, 
    COUNT(*) as AbnormalCount
FROM healthcare_data
WHERE TestResult = 'Abnormal'
GROUP BY Condition
ORDER BY AbnormalCount DESC;
