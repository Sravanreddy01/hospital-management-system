# Hospital Management System - Database Schema

## Overview
This document describes the database schema for the Hospital Management System. The schema includes 23 main tables with proper relationships, constraints, and indexes.

## Entity Relationship Diagram (Text Representation)

```
Users ←→ Roles
   ↓
Patients ←→ Insurances ←→ InsuranceClaims
   ↓         ↑
Appointments → Doctors → Departments
   ↓           ↑         ↑
MedicalRecords ←→ LabRequests → LabTests
   ↓              ↓         ↓
Prescriptions ←→ Medicines  LabReports
   ↓
Bills ←→ Payments
   ↓
Admissions → Rooms → Beds
   ↓
Feedback
   ↓
Notifications
   ↓
ActivityLogs
```

## Detailed Table Descriptions

### 1. users
Stores information about all system users (patients, doctors, staff, admins).

**Columns:**
- id (PK)
- username (Unique)
- email (Unique)
- password_hash
- first_name
- last_name
- phone
- profile_picture
- date_of_birth
- gender
- address
- is_active
- is_verified
- created_at
- updated_at
- role_id (FK to roles.id)

**Relationships:**
- One-to-One with patients (user_id)
- One-to-One with doctors (user_id)
- Many-to-One with roles (role_id)
- One-to-Many with notifications (user_id)
- One-to-Many with activity_logs (user_id)
- One-to-Many with feedback (user_id)

### 2. roles
Defines user roles and permissions in the system.

**Columns:**
- id (PK)
- name (Unique)
- description
- permissions
- created_at
- updated_at

**Relationships:**
- One-to-Many with users (role_id)

### 3. patients
Stores patient-specific information.

**Columns:**
- id (PK)
- user_id (Unique, FK to users.id)
- medical_record_number (Unique)
- blood_type
- emergency_contact_name
- emergency_contact_phone
- emergency_contact_relation
- insurance_provider
- insurance_policy_number
- allergies
- chronic_conditions
- current_medications
- created_at
- updated_at

**Relationships:**
- One-to-One with users (user_id)
- One-to-Many with appointments (patient_id)
- One-to-Many with medical_records (patient_id)
- One-to-Many with prescriptions (patient_id)
- One-to-Many with lab_reports (patient_id)
- One-to-Many with bills (patient_id)
- One-to-Many with payments (patient_id)
- One-to-Many with admissions (patient_id)
- One-to-Many with insurances (patient_id)
- One-to-Many with insurance_claims (patient_id)
- One-to-Many with feedback (patient_id)

### 4. doctors
Stores doctor-specific information.

**Columns:**
- id (PK)
- user_id (Unique, FK to users.id)
- employee_id (Unique)
- specialization
- license_number (Unique)
- education
- experience_years
- biography
- consultation_fee
- is_available
- created_at
- updated_at
- department_id (FK to departments.id)

**Relationships:**
- One-to-One with users (user_id)
- Many-to-One with departments (department_id)
- One-to-Many with appointments (doctor_id)
- One-to-Many with medical_records (doctor_id)
- One-to-Many with prescriptions (doctor_id)
- One-to-Many with lab_requests (doctor_id)
- One-to-Many with admissions (doctor_id)
- One-to-Many with feedback (doctor_id)

### 5. departments
Represents hospital departments.

**Columns:**
- id (PK)
- name (Unique)
- description
- head_doctor_id (FK to doctors.id)
- location
- contact_number
- is_active
- created_at
- updated_at

**Relationships:**
- One-to-Many with doctors (department_id)
- One-to-Many with appointments (department_id)

### 6. appointments
Stores patient-doctor appointments.

**Columns:**
- id (PK)
- appointment_number (Unique)
- appointment_date
- appointment_time
- reason
- status
- priority
- notes
- created_at
- updated_at
- patient_id (FK to patients.id)
- doctor_id (FK to doctors.id)
- department_id (FK to departments.id)

**Relationships:**
- Many-to-One with patients (patient_id)
- Many-to-One with doctors (doctor_id)
- Many-to-One with departments (department_id)
- One-to-Many with medical_records (appointment_id)
- One-to-Many with bills (appointment_id)

### 7. medical_records
Stores patient medical records.

**Columns:**
- id (PK)
- record_number (Unique)
- diagnosis
- symptoms
- treatment
- notes
- vitals
- allergies
- chronic_conditions
- current_medications
- created_at
- updated_at
- patient_id (FK to patients.id)
- doctor_id (FK to doctors.id)
- appointment_id (FK to appointments.id)

**Relationships:**
- Many-to-One with patients (patient_id)
- Many-to-One with doctors (doctor_id)
- Many-to-One with appointments (appointment_id)
- One-to-Many with prescriptions (medical_record_id)
- One-to-Many with lab_reports (medical_record_id)
- One-to-Many with bills (medical_record_id)
- One-to-Many with lab_requests (medical_record_id)
- One-to-Many with admissions (medical_record_id)

### 8. prescriptions
Stores doctor prescriptions for patients.

**Columns:**
- id (PK)
- prescription_number (Unique)
- dosage
- frequency
- duration
- instructions
- status
- prescribed_at
- expires_at
- dispensed_at
- created_at
- updated_at
- patient_id (FK to patients.id)
- doctor_id (FK to doctors.id)
- medical_record_id (FK to medical_records.id)

**Relationships:**
- Many-to-One with patients (patient_id)
- Many-to-One with doctors (doctor_id)
- Many-to-One with medical_records (medical_record_id)

### 9. medicines
Represents medicines in the pharmacy inventory.

**Columns:**
- id (PK)
- name
- generic_name
- manufacturer
- description
- dosage_form
- strength
- sku (Unique)
- batch_number
- quantity_in_stock
- reorder_level
- unit_price
- expiry_date
- supplier
- supplier_contact
- is_active
- created_at
- updated_at

**Relationships:**
- One-to-Many with prescriptions (medicine_id)

### 10. lab_tests
Represents laboratory test types.

**Columns:**
- id (PK)
- name
- description
- category
- normal_range
- unit
- price
- turnaround_time_hours
- is_active
- created_at
- updated_at

**Relationships:**
- One-to-Many with lab_reports (lab_test_id)
- One-to-Many with lab_requests (lab_test_id)

### 11. lab_reports
Stores laboratory test results.

**Columns:**
- id (PK)
- report_number (Unique)
- test_result
- remarks
- status
- requested_at
- completed_at
- reviewed_at
- created_at
- updated_at
- patient_id (FK to patients.id)
- doctor_id (FK to doctors.id)
- lab_test_id (FK to lab_tests.id)
- medical_record_id (FK to medical_records.id)

**Relationships:**
- Many-to-One with patients (patient_id)
- Many-to-One with doctors (doctor_id)
- Many-to-One with lab_tests (lab_test_id)
- Many-to-One with medical_records (medical_record_id)

### 12. lab_requests
Represents requests for laboratory tests.

**Columns:**
- id (PK)
- request_number (Unique)
- notes
- status
- requested_at
- sample_collected_at
- processed_at
- completed_at
- created_at
- updated_at
- patient_id (FK to patients.id)
- doctor_id (FK to doctors.id)
- lab_test_id (FK to lab_tests.id)
- medical_record_id (FK to medical_records.id)

**Relationships:**
- Many-to-One with patients (patient_id)
- Many-to-One with doctors (doctor_id)
- Many-to-One with lab_tests (lab_test_id)
- Many-to-One with medical_records (medical_record_id)
- One-to-Many with lab_reports (lab_request_id)

### 13. bills
Stores billing information.

**Columns:**
- id (PK)
- bill_number (Unique)
- description
- total_amount
- discount_amount
- tax_amount
- net_amount
- status
- billed_at
- due_at
- paid_at
- created_at
- updated_at
- patient_id (FK to patients.id)
- appointment_id (FK to appointments.id)
- medical_record_id (FK to medical_records.id)

**Relationships:**
- Many-to-One with patients (patient_id)
- Many-to-One with appointments (appointment_id)
- Many-to-One with medical_records (medical_record_id)
- One-to-Many with payments (bill_id)
- One-to-Many with insurance_claims (bill_id)

### 14. payments
Records payment transactions.

**Columns:**
- id (PK)
- payment_number (Unique)
- amount
- payment_method
- transaction_id (Unique)
- notes
- status
- payment_date
- created_at
- updated_at
- patient_id (FK to patients.id)
- bill_id (FK to bills.id)

**Relationships:**
- Many-to-One with patients (patient_id)
- Many-to-One with bills (bill_id)

### 15. rooms
Represents hospital rooms.

**Columns:**
- id (PK)
- room_number (Unique)
- room_type
- floor
- description
- daily_rate
- is_active
- status
- capacity
- current_occupancy
- created_at
- updated_at

**Relationships:**
- One-to-Many with beds (room_id)
- One-to-Many with admissions (room_id)

### 16. beds
Represents beds in hospital rooms.

**Columns:**
- id (PK)
- bed_number
- bed_type
- description
- is_active
- status
- created_at
- updated_at
- room_id (FK to rooms.id)

**Relationships:**
- Many-to-One with rooms (room_id)
- One-to-Many with admissions (bed_id)

### 17. admissions
Tracks patient admissions to the hospital.

**Columns:**
- id (PK)
- admission_number (Unique)
- admission_date
- discharge_date
- reason
- diagnosis
- status
- created_at
- updated_at
- patient_id (FK to patients.id)
- doctor_id (FK to doctors.id)
- room_id (FK to rooms.id)
- bed_id (FK to beds.id)
- medical_record_id (FK to medical_records.id)

**Relationships:**
- Many-to-One with patients (patient_id)
- Many-to-One with doctors (doctor_id)
- Many-to-One with rooms (room_id)
- Many-to-One with beds (bed_id)
- Many-to-One with medical_records (medical_record_id)
- One-to-Many with bills (admission_id)

### 18. notifications
Stores system notifications for users.

**Columns:**
- id (PK)
- title
- message
- notification_type
- is_read
- created_at
- read_at
- user_id (FK to users.id)

**Relationships:**
- Many-to-One with users (user_id)

### 19. feedback
Collects patient feedback.

**Columns:**
- id (PK)
- subject
- message
- rating
- category
- status
- submitted_at
- resolved_at
- created_at
- updated_at
- patient_id (FK to patients.id)
- doctor_id (FK to doctors.id)

**Relationships:**
- Many-to-One with patients (patient_id)
- Many-to-One with doctors (doctor_id)

### 20. activity_logs
Tracks system activities for audit purposes.

**Columns:**
- id (PK)
- action
- entity_type
- entity_id
- description
- ip_address
- user_agent
- timestamp
- user_id (FK to users.id)

**Relationships:**
- Many-to-One with users (user_id)

### 21. insurances
Stores patient insurance information.

**Columns:**
- id (PK)
- policy_number (Unique)
- provider
- plan_name
- group_number
- effective_date
- expiration_date
- copay_amount
- deductible_amount
- coverage_percentage
- is_active
- created_at
- updated_at
- patient_id (FK to patients.id)

**Relationships:**
- Many-to-One with patients (patient_id)
- One-to-Many with insurance_claims (insurance_id)

### 22. insurance_claims
Processes insurance claims.

**Columns:**
- id (PK)
- claim_number (Unique)
- description
- claimed_amount
- approved_amount
- notes
- status
- submitted_at
- approved_at
- processed_at
- created_at
- updated_at
- patient_id (FK to patients.id)
- insurance_id (FK to insurances.id)
- bill_id (FK to bills.id)

**Relationships:**
- Many-to-One with patients (patient_id)
- Many-to-One with insurances (insurance_id)
- Many-to-One with bills (bill_id)

## Indexes

All tables have the following indexes:
- Primary key indexes on id columns
- Unique indexes on email, username, and other unique fields
- Foreign key indexes for relationship optimization
- Composite indexes where appropriate for query performance

## Constraints

- Primary key constraints on all id columns
- Foreign key constraints to maintain referential integrity
- Unique constraints on fields that should be unique
- Not null constraints on required fields
- Check constraints where applicable (e.g., status fields)

## Data Types

- Integer for IDs and numeric values
- String/VARCHAR for names, descriptions, and text identifiers
- Text for longer content
- DateTime for timestamps
- Boolean for status flags
- Numeric/Decimal for monetary values
- Date for date-only fields

## Summary

This database schema provides a comprehensive foundation for a hospital management system with proper normalization, relationships, and constraints. It supports all the required modules including patient management, doctor scheduling, appointments, medical records, billing, laboratory services, pharmacy management, and administrative functions.