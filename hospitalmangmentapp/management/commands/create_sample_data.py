from django.core.management.base import BaseCommand
from hospitalmangmentapp.models import Department, Service, Doctor, Testimonial

class Command(BaseCommand):
    help = 'Create sample data for the hospital management system'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')
        
        # Clear existing data
        Department.objects.all().delete()
        Service.objects.all().delete()
        Doctor.objects.all().delete()
        Testimonial.objects.all().delete()
        
        # Create departments
        cardiology = Department.objects.create(
            name="Cardiology",
            description="Comprehensive heart care services including diagnosis, treatment, and prevention of heart diseases."
        )
        
        neurology = Department.objects.create(
            name="Neurology",
            description="Specialized care for disorders of the nervous system including brain, spinal cord, and nerves."
        )
        
        pediatrics = Department.objects.create(
            name="Pediatrics",
            description="Medical care for infants, children, and adolescents with specialized pediatric services."
        )
        
        orthopedics = Department.objects.create(
            name="Orthopedics",
            description="Diagnosis and treatment of disorders of the musculoskeletal system including bones, joints, and muscles."
        )
        
        # Create services
        Service.objects.create(
            name="Echocardiogram",
            description="Ultrasound imaging of the heart to assess cardiac function and structure.",
            department=cardiology,
            price=250.00
        )
        
        Service.objects.create(
            name="EEG (Electroencephalogram)",
            description="Test to detect electrical activity in the brain using small metal discs attached to the scalp.",
            department=neurology,
            price=300.00
        )
        
        Service.objects.create(
            name="Pediatric Check-up",
            description="Comprehensive health examination for children including growth assessment and vaccinations.",
            department=pediatrics,
            price=150.00
        )
        
        # Create doctors
        Doctor.objects.create(
            name="Sarah Johnson",
            specialization="Cardiologist",
            department=cardiology,
            bio="Dr. Sarah Johnson is a board-certified cardiologist with over 15 years of experience in treating complex heart conditions.",
            experience_years=15,
            education="MD from Harvard Medical School, Fellowship in Cardiology from Mayo Clinic",
            email="sarah.johnson@hospital.com",
            phone="+1-555-0101"
        )
        
        Doctor.objects.create(
            name="Michael Chen",
            specialization="Neurologist",
            department=neurology,
            bio="Dr. Michael Chen specializes in treating neurological disorders with expertise in stroke care and epilepsy.",
            experience_years=12,
            education="MD from Johns Hopkins University, Neurology residency at Mass General",
            email="michael.chen@hospital.com",
            phone="+1-555-0102"
        )
        
        Doctor.objects.create(
            name="Emily Rodriguez",
            specialization="Pediatrician",
            department=pediatrics,
            bio="Dr. Emily Rodriguez is dedicated to providing compassionate care for children from infancy through adolescence.",
            experience_years=8,
            education="MD from Stanford University, Pediatrics residency at Children's Hospital",
            email="emily.rodriguez@hospital.com",
            phone="+1-555-0103"
        )
        
        # Create testimonials
        Testimonial.objects.create(
            patient_name="John Smith",
            rating=5,
            message="The care I received at this hospital was exceptional. The doctors and nurses were professional and compassionate.",
            approved=True
        )
        
        Testimonial.objects.create(
            patient_name="Maria Garcia",
            rating=5,
            message="Dr. Johnson saved my life. I'm forever grateful for the excellent cardiac care I received.",
            approved=True
        )
        
        Testimonial.objects.create(
            patient_name="Robert Wilson",
            rating=4,
            message="Great experience overall. The staff was friendly and the facilities were clean and modern.",
            approved=True
        )
        
        self.stdout.write(self.style.SUCCESS('Sample data created successfully!'))
        self.stdout.write(f'Created {Department.objects.count()} departments')
        self.stdout.write(f'Created {Service.objects.count()} services')
        self.stdout.write(f'Created {Doctor.objects.count()} doctors')
        self.stdout.write(f'Created {Testimonial.objects.count()} testimonials')
