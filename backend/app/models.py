from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field

class VoiceReportRequest(BaseModel):
    transcript: Optional[str] = Field(None, description="Spoken transcript from user or client speech recognition")
    audio_base64: Optional[str] = Field(None, description="Raw audio recording in base64 format")
    audio_format: Optional[str] = Field("audio/webm", description="MIME format of the audio")
    citizen_name: Optional[str] = Field("Anonymous Citizen", description="Reported or identified citizen name")
    citizen_phone: Optional[str] = Field("+91 98765 43210", description="Citizen mobile number for SMS dispatch")
    ward_id: Optional[str] = Field("Ward 108 - Kukatpally", description="Assigned Municipal Ward")

class VoiceQueryRequest(BaseModel):
    query: str = Field(..., description="Voice spoken query string e.g. status of ticket NV-1002")

class TicketStatusUpdateRequest(BaseModel):
    status: str = Field(..., description="New status: Reported | Assigned | In Progress | Resolved | Rejected")
    resolution_notes: Optional[str] = Field(None, description="Resolution or investigation notes by officer")
    officer_name: Optional[str] = Field("Ward Officer", description="Name of the updating municipal officer")

class GrievanceTicket(BaseModel):
    id: str
    ticket_number: str
    department: str
    grievance_type: str
    landmark: str
    ward: str
    severity: str
    status: str
    transcript: str
    detected_language: str
    citizen_name: str
    citizen_phone: str
    sla_hours: int
    sla_deadline: str
    created_at: str
    updated_at: str
    resolution_notes: Optional[str] = None
    upvotes: int = 1
    is_duplicate_clustered: bool = False
    cluster_parent_id: Optional[str] = None

class DepartmentSummary(BaseModel):
    name: str
    code: str
    active_tickets: int
    critical_count: int
    avg_resolution_hours: float
    officer_in_charge: str

class MunicipalAnalytics(BaseModel):
    total_tickets: int
    resolved_tickets: int
    pending_tickets: int
    critical_tickets: int
    resolution_rate: float
    avg_sla_hours: float
    active_wards: int
    languages_breakdown: dict
