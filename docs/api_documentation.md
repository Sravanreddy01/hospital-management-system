# Hospital Management System - API Documentation

## Overview

This document provides comprehensive API documentation for the Hospital Management System. All endpoints follow RESTful conventions and return JSON responses.

**Base URL**: `http://localhost:5000/api/v1`

**Authentication**: Bearer Token (JWT) required for protected endpoints

---

## Authentication

### Register Patient

**POST** `/auth/register`

Register a new patient account.

**Request Body**:
```json
{
  "username": "string",
  "email": "string",
  "password": "string",
  "first_name": "string",
  "last_name": "string",
  "date_of_birth": "YYYY-MM-DD",
  "gender": "Male|Female|Other",
  "phone": "string",
  "address": "string"
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Registration successful",
  "data": {
    "user_id": 1,
    "username": "string",
    "email": "string"
  }
}
```

### Login

**POST** `/auth/login`

Authenticate user and receive access token.

**Request Body**:
```json
{
  "username": "string",
  "password": "string"
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Login successful",
  "data": {
    "token": "jwt_token_string",
    "user": {
      "id": 1,
      "username": "string",
      "email": "string",
      "role": "patient"
    }
  }
}
```

### Logout

**POST** `/auth/logout`

Logout current user (requires authentication).

**Headers**: `Authorization: Bearer <token>`

**Response**:
```json
{
  "status": "success",
  "message": "Logout successful"
}
```

### Forgot Password

**POST** `/auth/forgot-password`

Request password reset email.

**Request Body**:
```json
{
  "email": "string"
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Password reset email sent"
}
```

### Reset Password

**POST** `/auth/reset-password/<token>`

Reset password using token from email.

**Request Body**:
```json
{
  "password": "string",
  "confirm_password": "string"
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Password reset successful"
}
```

---

## Patient Endpoints

### Get Profile

**GET** `/patient/profile`

Get current patient's profile.

**Headers**: `Authorization: Bearer <token>`

**Response**:
```json
{
  "status": "success",
  "data": {
    "id": 1,
    "user_id": 1,
    "first_name": "John",
    "last_name": "Doe",
    "date_of_birth": "1990-01-01",
    "gender": "Male",
    "phone": "1234567890",
    "address": "123 Main St",
    "blood_group": "O+",
    "allergies": "None",
    "medical_history": "None"
  }
}
```

### Update Profile

**PUT** `/patient/profile`

Update patient profile.

**Headers**: `Authorization: Bearer <token>`

**Request Body**:
```json
{
  "phone": "string",
  "address": "string",
  "emergency_contact_name": "string",
  "emergency_contact_phone": "string"
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Profile updated successfully",
  "data": { /* updated profile */ }
}
```

### Get Appointments

**GET** `/patient/appointments`

Get patient's appointments with pagination.

**Headers**: `Authorization: Bearer <token>`

**Query Parameters**:
- `page` (optional): Page number (default: 1)
- `per_page` (optional): Items per page (default: 10)
- `status` (optional): Filter by status (Scheduled, Confirmed, Cancelled, Completed)

**Response**:
```json
{
  "status": "success",
  "data": {
    "appointments": [
      {
        "id": 1,
        "doctor_name": "Dr. Jane Smith",
        "department": "Cardiology",
        "date": "2024-01-15",
        "time": "10:00",
        "status": "Scheduled",
        "reason": "Regular checkup"
      }
    ],
    "total": 10,
    "pages": 1,
    "current_page": 1
  }
}
```

### Book Appointment

**POST** `/patient/appointments/book`

Book a new appointment.

**Headers**: `Authorization: Bearer <token>`

**Request Body**:
```json
{
  "doctor_id": 1,
  "department_id": 1,
  "date": "2024-01-15",
  "time": "10:00",
  "reason": "Regular checkup"
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Appointment booked successfully",
  "data": {
    "id": 1,
    "appointment_number": "APT20240115001",
    "status": "Scheduled"
  }
}
```

### Cancel Appointment

**DELETE** `/patient/appointments/<appointment_id>/cancel`

Cancel an appointment.

**Headers**: `Authorization: Bearer <token>`

**Response**:
```json
{
  "status": "success",
  "message": "Appointment cancelled successfully"
}
```

### Get Medical Records

**GET** `/patient/medical-records`

Get patient's medical records.

**Headers**: `Authorization: Bearer <token>`

**Query Parameters**:
- `page` (optional): Page number (default: 1)
- `per_page` (optional): Items per page (default: 10)

**Response**:
```json
{
  "status": "success",
  "data": {
    "records": [
      {
        "id": 1,
        "doctor_name": "Dr. Jane Smith",
        "diagnosis": "Hypertension",
        "treatment": "Medication and lifestyle changes",
        "date": "2024-01-15"
      }
    ],
    "total": 5
  }
}
```

### Get Prescriptions

**GET** `/patient/prescriptions`

Get patient's prescriptions.

**Headers**: `Authorization: Bearer <token>`

**Response**:
```json
{
  "status": "success",
  "data": {
    "prescriptions": [
      {
        "id": 1,
        "medication": "Lisinopril 10mg",
        "dosage": "Once daily",
        "frequency": "Daily",
        "duration": "30 days",
        "instructions": "Take with food",
        "doctor_name": "Dr. Jane Smith"
      }
    ]
  }
}
```

### Get Bills

**GET** `/patient/bills`

Get patient's billing information.

**Headers**: `Authorization: Bearer <token>`

**Query Parameters**:
- `page` (optional): Page number (default: 1)
- `per_page` (optional): Items per page (default: 10)
- `status` (optional): Filter by status (Pending, Paid, Partial)

**Response**:
```json
{
  "status": "success",
  "data": {
    "bills": [
      {
        "id": 1,
        "invoice_number": "INV20240115001",
        "total_amount": 150.00,
        "paid_amount": 0.00,
        "balance": 150.00,
        "status": "Pending",
        "date": "2024-01-15"
      }
    ],
    "total": 3
  }
}
```

### Submit Feedback

**POST** `/patient/feedback`

Submit patient feedback.

**Headers**: `Authorization: Bearer <token>`

**Request Body**:
```json
{
  "subject": "string",
  "message": "string",
  "rating": 5,
  "category": "Service|Doctor|Facility|Billing"
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Feedback submitted successfully",
  "data": {
    "id": 1,
    "subject": "string",
    "rating": 5,
    "status": "Pending"
  }
}
```

---

## Doctor Endpoints

### Get Profile

**GET** `/doctor/profile`

Get doctor's profile.

**Headers**: `Authorization: Bearer <token>`

**Response**:
```json
{
  "status": "success",
  "data": {
    "id": 1,
    "first_name": "Jane",
    "last_name": "Smith",
    "specialization": "Cardiology",
    "license_number": "DOC12345",
    "experience": 10,
    "department": "Cardiology",
    "consultation_fee": 100.00
  }
}
```

### Get Today's Appointments

**GET** `/doctor/appointments/today`

Get today's appointments for the doctor.

**Headers**: `Authorization: Bearer <token>`

**Response**:
```json
{
  "status": "success",
  "data": {
    "appointments": [
      {
        "id": 1,
        "patient_name": "John Doe",
        "time": "10:00",
        "status": "Scheduled",
        "reason": "Regular checkup"
      }
    ]
  }
}
```

### Get Patient Records

**GET** `/doctor/patients/<patient_id>/records`

Get patient's medical records.

**Headers**: `Authorization: Bearer <token>`

**Response**:
```json
{
  "status": "success",
  "data": {
    "patient": {
      "id": 1,
      "name": "John Doe",
      "age": 34,
      "blood_group": "O+",
      "allergies": "None"
    },
    "records": [
      {
        "id": 1,
        "diagnosis": "Hypertension",
        "treatment": "Medication",
        "date": "2024-01-15"
      }
    ]
  }
}
```

### Create Medical Record

**POST** `/doctor/medical-records`

Create a new medical record.

**Headers**: `Authorization: Bearer <token>`

**Request Body**:
```json
{
  "patient_id": 1,
  "appointment_id": 1,
  "diagnosis": "string",
  "treatment": "string",
  "notes": "string",
  "vitals": {
    "blood_pressure": "120/80",
    "heart_rate": 72,
    "temperature": 98.6
  }
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Medical record created successfully",
  "data": {
    "id": 1,
    "record_number": "MR20240115001"
  }
}
```

### Create Prescription

**POST** `/doctor/prescriptions`

Create a new prescription.

**Headers**: `Authorization: Bearer <token>`

**Request Body**:
```json
{
  "patient_id": 1,
  "appointment_id": 1,
  "medications": [
    {
      "name": "Lisinopril",
      "dosage": "10mg",
      "frequency": "Once daily",
      "duration": "30 days",
      "instructions": "Take with food"
    }
  ]
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Prescription created successfully",
  "data": {
    "id": 1,
    "prescription_number": "RX20240115001"
  }
}
```

### Request Lab Test

**POST** `/doctor/lab-requests`

Request a laboratory test.

**Headers**: `Authorization: Bearer <token>`

**Request Body**:
```json
{
  "patient_id": 1,
  "lab_test_id": 1,
  "appointment_id": 1,
  "notes": "Fasting required"
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Lab test requested successfully",
  "data": {
    "id": 1,
    "request_number": "LAB20240115001",
    "status": "Pending"
  }
}
```

### Update Availability

**PUT** `/doctor/availability`

Update doctor's availability.

**Headers**: `Authorization: Bearer <token>`

**Request Body**:
```json
{
  "is_available": true,
  "schedule": [
    {
      "day": "Monday",
      "start_time": "09:00",
      "end_time": "17:00"
    }
  ]
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Availability updated successfully"
}
```

### Get Revenue Summary

**GET** `/doctor/revenue`

Get doctor's revenue summary.

**Headers**: `Authorization: Bearer <token>`

**Query Parameters**:
- `period` (optional): week, month, year (default: month)

**Response**:
```json
{
  "status": "success",
  "data": {
    "total_revenue": 5000.00,
    "appointments_count": 50,
    "average_per_appointment": 100.00,
    "period": "month"
  }
}
```

---

## Admin Endpoints

### Get Dashboard Stats

**GET** `/admin/dashboard`

Get dashboard statistics.

**Headers**: `Authorization: Bearer <token>`

**Response**:
```json
{
  "status": "success",
  "data": {
    "total_patients": 1500,
    "total_doctors": 25,
    "total_appointments": 5000,
    "total_revenue": 250000.00,
    "active_admissions": 45,
    "pending_lab_requests": 12
  }
}
```

### Get Patients

**GET** `/admin/patients`

Get all patients with pagination.

**Headers**: `Authorization: Bearer <token>`

**Query Parameters**:
- `page` (optional): Page number (default: 1)
- `per_page` (optional): Items per page (default: 10)
- `search` (optional): Search by name or email

**Response**:
```json
{
  "status": "success",
  "data": {
    "patients": [
      {
        "id": 1,
        "name": "John Doe",
        "email": "john@example.com",
        "phone": "1234567890",
        "registration_date": "2024-01-01"
      }
    ],
    "total": 1500,
    "pages": 150
  }
}
```

### Get Doctors

**GET** `/admin/doctors`

Get all doctors with pagination.

**Headers**: `Authorization: Bearer <token>`

**Query Parameters**:
- `page` (optional): Page number (default: 1)
- `per_page` (optional): Items per page (default: 10)
- `department` (optional): Filter by department

**Response**:
```json
{
  "status": "success",
  "data": {
    "doctors": [
      {
        "id": 1,
        "name": "Dr. Jane Smith",
        "specialization": "Cardiology",
        "department": "Cardiology",
        "experience": 10,
        "is_active": true
      }
    ],
    "total": 25
  }
}
```

### Create Doctor

**POST** `/admin/doctors`

Create a new doctor.

**Headers**: `Authorization: Bearer <token>`

**Request Body**:
```json
{
  "username": "string",
  "email": "string",
  "password": "string",
  "first_name": "string",
  "last_name": "string",
  "specialization": "string",
  "license_number": "string",
  "department_id": 1,
  "experience": 10,
  "consultation_fee": 100.00
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Doctor created successfully",
  "data": {
    "id": 1,
    "employee_id": "DOC20240115001"
  }
}
```

### Get Departments

**GET** `/admin/departments`

Get all departments.

**Headers**: `Authorization: Bearer <token>`

**Response**:
```json
{
  "status": "success",
  "data": [
    {
      "id": 1,
      "name": "Cardiology",
      "description": "Heart and cardiovascular care",
      "doctors_count": 5
    }
  ]
}
```

### Create Department

**POST** `/admin/departments`

Create a new department.

**Headers**: `Authorization: Bearer <token>`

**Request Body**:
```json
{
  "name": "string",
  "description": "string"
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Department created successfully",
  "data": {
    "id": 1,
    "name": "string"
  }
}
```

### Get Activity Logs

**GET** `/admin/activity-logs`

Get system activity logs.

**Headers**: `Authorization: Bearer <token>`

**Query Parameters**:
- `page` (optional): Page number (default: 1)
- `per_page` (optional): Items per page (default: 50)
- `user_id` (optional): Filter by user
- `action` (optional): Filter by action
- `entity_type` (optional): Filter by entity type

**Response**:
```json
{
  "status": "success",
  "data": {
    "logs": [
      {
        "id": 1,
        "user": "John Doe",
        "action": "LOGIN",
        "entity_type": "User",
        "description": "User logged in",
        "timestamp": "2024-01-15T10:00:00Z",
        "ip_address": "192.168.1.1"
      }
    ],
    "total": 1000
  }
}
```

---

## Appointment Endpoints

### Get Available Slots

**GET** `/appointments/available-slots`

Get available appointment slots for a doctor.

**Query Parameters**:
- `doctor_id` (required): Doctor ID
- `date` (required): Date (YYYY-MM-DD)

**Response**:
```json
{
  "status": "success",
  "data": {
    "doctor_id": 1,
    "date": "2024-01-15",
    "available_slots": [
      "09:00",
      "10:00",
      "11:00",
      "14:00",
      "15:00"
    ]
  }
}
```

### Reschedule Appointment

**PUT** `/appointments/<appointment_id>/reschedule`

Reschedule an appointment.

**Headers**: `Authorization: Bearer <token>`

**Request Body**:
```json
{
  "date": "2024-01-16",
  "time": "14:00",
  "reason": "Patient request"
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Appointment rescheduled successfully",
  "data": {
    "id": 1,
    "date": "2024-01-16",
    "time": "14:00"
  }
}
```

---

## Billing Endpoints

### Create Bill

**POST** `/billing/bills`

Create a new bill.

**Headers**: `Authorization: Bearer <token>`

**Request Body**:
```json
{
  "patient_id": 1,
  "appointment_id": 1,
  "description": "Consultation fee",
  "total_amount": 100.00,
  "discount": 0.00,
  "tax_amount": 0.00
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Bill created successfully",
  "data": {
    "id": 1,
    "invoice_number": "INV20240115001",
    "total_amount": 100.00
  }
}
```

### Process Payment

**POST** `/billing/payments`

Process a payment for a bill.

**Headers**: `Authorization: Bearer <token>`

**Request Body**:
```json
{
  "bill_id": 1,
  "amount": 100.00,
  "payment_method": "Card|Cash|Insurance|Online",
  "transaction_id": "string"
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Payment processed successfully",
  "data": {
    "id": 1,
    "payment_number": "PAY20240115001",
    "amount": 100.00
  }
}
```

### Get Revenue Report

**GET** `/billing/revenue-report`

Get revenue report (admin only).

**Headers**: `Authorization: Bearer <token>`

**Query Parameters**:
- `period` (optional): week, month, year (default: month)
- `department` (optional): Filter by department

**Response**:
```json
{
  "status": "success",
  "data": {
    "total_revenue": 50000.00,
    "total_bills": 500,
    "paid_bills": 450,
    "pending_bills": 50,
    "average_bill_amount": 100.00,
    "period": "month"
  }
}
```

---

## Health Check

### Health Status

**GET** `/health`

Check application health status.

**Response**:
```json
{
  "status": "healthy",
  "service": "Hospital Management System",
  "version": "1.0.0",
  "database": "healthy",
  "dependencies": {
    "mysql": "healthy",
    "redis": "healthy"
  }
}
```

---

## Error Responses

All endpoints may return error responses in the following format:

```json
{
  "status": "error",
  "message": "Error description",
  "code": 400,
  "timestamp": "2024-01-15T10:00:00Z"
}
```

### Common HTTP Status Codes

- `200 OK`: Request successful
- `201 Created`: Resource created successfully
- `400 Bad Request`: Invalid request data
- `401 Unauthorized`: Authentication required or invalid
- `403 Forbidden`: Insufficient permissions
- `404 Not Found`: Resource not found
- `409 Conflict`: Resource conflict (e.g., duplicate)
- `429 Too Many Requests`: Rate limit exceeded
- `500 Internal Server Error`: Server error

---

## Rate Limiting

API endpoints are rate-limited to prevent abuse:

- General endpoints: 30 requests per minute
- API endpoints: 10 requests per minute

Rate limit headers are included in responses:
- `X-RateLimit-Limit`: Request limit
- `X-RateLimit-Remaining`: Remaining requests
- `X-RateLimit-Reset`: Reset time (Unix timestamp)

---

## Pagination

List endpoints support pagination using the following query parameters:

- `page`: Page number (default: 1)
- `per_page`: Items per page (default: 10, max: 100)

Paginated responses include:
- `total`: Total number of items
- `pages`: Total number of pages
- `current_page`: Current page number

---

## Filtering and Sorting

Many endpoints support filtering and sorting via query parameters:

- Filter: `?status=Pending`
- Sort: `?sort=date&order=desc`
- Search: `?search=john`

---

## Webhooks

The system supports webhooks for real-time notifications:

### Register Webhook

**POST** `/webhooks/register`

**Request Body**:
```json
{
  "url": "https://your-domain.com/webhook",
  "events": ["appointment.created", "bill.paid"],
  "secret": "your_webhook_secret"
}
```

### Webhook Events

- `appointment.created`: New appointment created
- `appointment.cancelled`: Appointment cancelled
- `bill.paid`: Bill payment received
- `lab_report.completed`: Lab report completed
- `prescription.created`: New prescription created

---

## SDKs

Official SDKs are available for:

- Python: `pip install hospital-management-sdk`
- JavaScript: `npm install hospital-management-sdk`
- Java: Available via Maven

---

## Support

For API support, contact:
- Email: api-support@hospital.com
- Documentation: https://docs.hospital.com/api
- Status Page: https://status.hospital.com
