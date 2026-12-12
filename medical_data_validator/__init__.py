"""
Medical Data Validator - A comprehensive validation library for healthcare datasets.

This package provides tools for validating medical data including schema validation,
PHI/PII detection, data quality checks, and medical code validation.
"""

__version__ = "2.1.2"
__author__ = "Rana Ehtasham Ali"
__email__ = "ranaehtashamali1@gmail.com"

from .core import (
    MedicalDataValidator,
    ValidationIssue,
    ValidationResult,
    ValidationRule,
)
from .extensions import (
    CustomValidator,
    MedicalProfiles,
    ValidationProfile,
    ValidationRegistry,
    create_custom_validator,
    get_profile,
    list_available_profiles,
    registry,
)
from .performance import (
    BatchValidator,
    OptimizedMedicalDataValidator,
    PerformanceMonitor,
    ValidationCache,
    performance_monitor,
    timed_validation,
)
from .validators import (
    DataQualityChecker,
    DateValidator,
    MedicalCodeValidator,
    PHIDetector,
    RangeValidator,
    SchemaValidator,
)

try:
    from .compliance import ComplianceStandard
    from .plugins import (
        FHIRCompliancePlugin,
        SNOMEDCompliancePlugin,
        discover_plugins,
        load_compliance_plugins,
    )
except ImportError:
    ComplianceStandard = None  # type: ignore
    FHIRCompliancePlugin = None  # type: ignore
    SNOMEDCompliancePlugin = None  # type: ignore
    discover_plugins = None  # type: ignore
    load_compliance_plugins = None  # type: ignore

__all__ = [
    # Core classes
    "MedicalDataValidator",
    "ValidationResult",
    "ValidationIssue",
    "ValidationRule",
    # Built-in validators
    "SchemaValidator",
    "PHIDetector",
    "DataQualityChecker",
    "MedicalCodeValidator",
    "RangeValidator",
    "DateValidator",
    # Extension framework
    "CustomValidator",
    "ValidationProfile",
    "ValidationRegistry",
    "MedicalProfiles",
    "create_custom_validator",
    "get_profile",
    "list_available_profiles",
    "registry",
    # Performance optimization
    "ValidationCache",
    "BatchValidator",
    "PerformanceMonitor",
    "OptimizedMedicalDataValidator",
    "timed_validation",
    "performance_monitor",
    # Pluggable compliance standards & discovery SDK
    "ComplianceStandard",
    "FHIRCompliancePlugin",
    "SNOMEDCompliancePlugin",
    "discover_plugins",
    "load_compliance_plugins",
]
