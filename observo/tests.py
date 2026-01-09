from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from decimal import Decimal
from django.utils import timezone
from observo.models import Animal, Observ
from observo.forms import AnimalForm, ObservForm, SignUpForm


class AnimalModelTest(TestCase):
    """Tests unitaires pour le modèle Animal"""
    
    def setUp(self):
        self.animal = Animal.objects.create(
            nom_commun="Renard roux",
            nom_savant="Vulpes vulpes",
            embranchement="Chordata",
            classe="Mammalia",
            ordre="Carnivora",
            sous_ordre="Caniformia",
            famille="Canidae",
            genre="Vulpes",
            statut_conservation="LC",
            description="Le renard roux est l'espèce de renard la plus répandue."
        )
    
    def test_animal_creation(self):
        """Test de création d'un animal"""
        self.assertEqual(self.animal.nom_commun, "Renard roux")
        self.assertEqual(self.animal.nom_savant, "Vulpes vulpes")
        self.assertEqual(self.animal.statut_conservation, "LC")
    
    def test_animal_str(self):
        """Test de la méthode __str__"""
        self.assertEqual(str(self.animal), "Renard roux")
    
    def test_animal_statut_conservation_choices(self):
        """Test des choix valides pour statut_conservation"""
        valid_statuses = ['EX', 'EW', 'CR', 'EN', 'VU', 'NT', 'LC', 'DD', 'NE']
        for status in valid_statuses:
            animal = Animal.objects.create(
                nom_commun=f"Test {status}",
                nom_savant=f"Test {status}",
                embranchement="Test",
                classe="Test",
                ordre="Test",
                famille="Test",
                genre="Test",
                statut_conservation=status,
                description="Test"
            )
            self.assertEqual(animal.statut_conservation, status)
    
    def test_animal_sous_ordre_optionnel(self):
        """Test que sous_ordre peut être null"""
        animal = Animal.objects.create(
            nom_commun="Test Animal",
            nom_savant="Test scientifique",
            embranchement="Test",
            classe="Test",
            ordre="Test",
            famille="Test",
            genre="Test",
            statut_conservation="LC",
            description="Test"
        )
        self.assertIsNone(animal.sous_ordre)


class ObservModelTest(TestCase):
    """Tests unitaires pour le modèle Observ"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.animal = Animal.objects.create(
            nom_commun="Loup gris",
            nom_savant="Canis lupus",
            embranchement="Chordata",
            classe="Mammalia",
            ordre="Carnivora",
            famille="Canidae",
            genre="Canis",
            statut_conservation="LC",
            description="Le loup gris"
        )
        self.observation = Observ.objects.create(
            date=timezone.now(),
            latitude=Decimal("45.764043"),
            longitude=Decimal("4.835659"),
            animal=self.animal,
            description="Observation test",
            auteur=self.user
        )
    
    def test_observ_creation(self):
        """Test de création d'une observation"""
        self.assertEqual(self.observation.animal, self.animal)
        self.assertEqual(self.observation.auteur, self.user)
        self.assertEqual(self.observation.latitude, Decimal("45.764043"))
        self.assertEqual(self.observation.longitude, Decimal("4.835659"))
    
    def test_observ_str(self):
        """Test de la méthode __str__"""
        self.assertEqual(str(self.observation), "Loup gris")
    
    def test_observ_cascade_delete_animal(self):
        """Test de la suppression en cascade lors de la suppression d'un animal"""
        animal_id = self.animal.id
        observ_id = self.observation.id
        self.animal.delete()
        self.assertFalse(Observ.objects.filter(pk=observ_id).exists())
    
    def test_observ_cascade_delete_user(self):
        """Test de la suppression en cascade lors de la suppression d'un utilisateur"""
        observ_id = self.observation.id
        self.user.delete()
        self.assertFalse(Observ.objects.filter(pk=observ_id).exists())


class AnimalFormTest(TestCase):
    """Tests unitaires pour AnimalForm"""
    
    def test_animal_form_valid_data(self):
        """Test du formulaire avec des données valides"""
        form_data = {
            'nom_commun': 'Tigre',
            'nom_savant': 'Panthera tigris',
            'embranchement': 'Chordata',
            'classe': 'Mammalia',
            'ordre': 'Carnivora',
            'sous_ordre': 'Feliformia',
            'famille': 'Felidae',
            'genre': 'Panthera',
            'statut_conservation': 'EN',
            'description': 'Le tigre est un grand félin'
        }
        form = AnimalForm(data=form_data)
        self.assertTrue(form.is_valid())
    
    def test_animal_form_missing_required_field(self):
        """Test du formulaire avec un champ obligatoire manquant"""
        form_data = {
            'nom_savant': 'Panthera tigris',
            'embranchement': 'Chordata',
            'classe': 'Mammalia',
            'ordre': 'Carnivora',
            'famille': 'Felidae',
            'genre': 'Panthera',
            'statut_conservation': 'EN',
            'description': 'Test'
        }
        form = AnimalForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('nom_commun', form.errors)


class ObservFormTest(TestCase):
    """Tests unitaires pour ObservForm"""
    
    def setUp(self):
        self.animal = Animal.objects.create(
            nom_commun="Test Animal",
            nom_savant="Test scientifique",
            embranchement="Test",
            classe="Test",
            ordre="Test",
            famille="Test",
            genre="Test",
            statut_conservation="LC",
            description="Test"
        )
    
    def test_observ_form_valid_data(self):
        """Test du formulaire avec des données valides"""
        form_data = {
            'animal': self.animal.id,
            'date': '2024-03-12T06:45',
            'latitude': '45.764043',
            'longitude': '4.835659',
            'description': 'Test observation'
        }
        form = ObservForm(data=form_data)
        self.assertTrue(form.is_valid())
    
    def test_observ_form_missing_required_field(self):
        """Test du formulaire avec un champ obligatoire manquant"""
        form_data = {
            'animal': self.animal.id,
            'date': '2024-03-12T06:45',
            'latitude': '45.764043',
            'description': 'Test observation'
        }
        form = ObservForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('longitude', form.errors)
    
    def test_observ_form_excludes_auteur(self):
        """Test que le champ auteur est exclu du formulaire"""
        form = ObservForm()
        self.assertNotIn('auteur', form.fields)


class SignUpFormTest(TestCase):
    """Tests unitaires pour SignUpForm"""
    
    def test_signup_form_regular_user(self):
        """Test de création d'un utilisateur régulier"""
        form_data = {
            'username': 'newuser',
            'password1': 'testpass123!',
            'password2': 'testpass123!',
            'est_admin': False
        }
        form = SignUpForm(data=form_data)
        self.assertTrue(form.is_valid())
        user = form.save()
        self.assertFalse(user.is_superuser)
        self.assertFalse(user.is_staff)
    
    def test_signup_form_admin_user(self):
        """Test de création d'un utilisateur admin"""
        form_data = {
            'username': 'adminuser',
            'password1': 'testpass123!',
            'password2': 'testpass123!',
            'est_admin': True
        }
        form = SignUpForm(data=form_data)
        self.assertTrue(form.is_valid())
        user = form.save()
        self.assertTrue(user.is_superuser)
        self.assertTrue(user.is_staff)


class AboutViewTest(TestCase):
    """Tests pour la vue about"""
    
    def test_about_view_status_code(self):
        """Test que la page about est accessible"""
        response = self.client.get(reverse('about'))
        self.assertEqual(response.status_code, 200)
    
    def test_about_view_template(self):
        """Test que le bon template est utilisé"""
        response = self.client.get(reverse('about'))
        self.assertTemplateUsed(response, 'about.html')


class AnimalViewsTest(TestCase):
    """Tests d'intégration pour les vues Animal"""
    
    def setUp(self):
        self.client = Client()
        self.admin = User.objects.create_superuser(
            username='admin',
            password='admin123',
            email='admin@test.com'
        )
        self.user = User.objects.create_user(
            username='user',
            password='user123'
        )
        self.animal = Animal.objects.create(
            nom_commun="Renard roux",
            nom_savant="Vulpes vulpes",
            embranchement="Chordata",
            classe="Mammalia",
            ordre="Carnivora",
            famille="Canidae",
            genre="Vulpes",
            statut_conservation="LC",
            description="Le renard roux est une espèce commune"
        )
    
    def test_animal_list_view(self):
        """Test de la vue liste des animaux"""
        response = self.client.get(reverse('animal_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'animal_list.html')
        self.assertContains(response, 'Renard roux')
    
    def test_animal_detail_view(self):
        """Test de la vue détail d'un animal"""
        response = self.client.get(reverse('animal', args=[self.animal.id]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'animal.html')
        self.assertContains(response, 'Renard roux')
        self.assertContains(response, 'Vulpes vulpes')
    
    def test_new_animal_view_requires_admin(self):
        """Test que seul un admin peut ajouter un animal"""
        response = self.client.get(reverse('newAnimal'))
        self.assertEqual(response.status_code, 302)  # Redirect to login
        
        self.client.login(username='user', password='user123')
        response = self.client.get(reverse('newAnimal'))
        self.assertEqual(response.status_code, 302)  # Redirect car pas admin
        
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('newAnimal'))
        self.assertEqual(response.status_code, 200)
    
    
    def test_edit_animal_view_requires_admin(self):
        """Test que seul un admin peut modifier un animal"""
        self.client.login(username='user', password='user123')
        response = self.client.get(reverse('editAnimal', args=[self.animal.id]))
        self.assertEqual(response.status_code, 302)
        
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('editAnimal', args=[self.animal.id]))
        self.assertEqual(response.status_code, 200)
    
    def test_edit_animal_view_post(self):
        """Test de modification d'un animal"""
        self.client.login(username='admin', password='admin123')
        data = {
            'nom_commun': 'Renard roux modifié',
            'nom_savant': 'Vulpes vulpes',
            'embranchement': 'Chordata',
            'classe': 'Mammalia',
            'ordre': 'Carnivora',
            'famille': 'Canidae',
            'genre': 'Vulpes',
            'statut_conservation': 'LC',
            'description': 'Description modifiée'
        }
        response = self.client.post(reverse('editAnimal', args=[self.animal.id]), data)
        self.animal.refresh_from_db()
        self.assertEqual(self.animal.nom_commun, 'Renard roux modifié')
        self.assertRedirects(response, reverse('animal', args=[self.animal.id]))
    
    def test_delete_animal_view_requires_admin(self):
        """Test que seul un admin peut supprimer un animal"""
        self.client.login(username='user', password='user123')
        response = self.client.get(reverse('deleteAnimal', args=[self.animal.id]))
        self.assertEqual(response.status_code, 302)
        
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('deleteAnimal', args=[self.animal.id]))
        self.assertEqual(response.status_code, 200)
    


class ObservationViewsTest(TestCase):
    """Tests d'intégration pour les vues Observation"""
    
    def setUp(self):
        self.client = Client()
        self.admin = User.objects.create_superuser(
            username='admin',
            password='admin123',
            email='admin@test.com'
        )
        self.user1 = User.objects.create_user(
            username='user1',
            password='user123'
        )
        self.user2 = User.objects.create_user(
            username='user2',
            password='user123'
        )
        self.animal = Animal.objects.create(
            nom_commun="Renard roux",
            nom_savant="Vulpes vulpes",
            embranchement="Chordata",
            classe="Mammalia",
            ordre="Carnivora",
            famille="Canidae",
            genre="Vulpes",
            statut_conservation="LC",
            description="Test"
        )
        self.observ_user1 = Observ.objects.create(
            date=timezone.now(),
            latitude=Decimal("45.764043"),
            longitude=Decimal("4.835659"),
            animal=self.animal,
            description="Observation de user1",
            auteur=self.user1
        )
        self.observ_user2 = Observ.objects.create(
            date=timezone.now(),
            latitude=Decimal("48.856600"),
            longitude=Decimal("2.352200"),
            animal=self.animal,
            description="Observation de user2",
            auteur=self.user2
        )
    
    def test_observations_list_requires_login(self):
        """Test que la liste des observations nécessite une connexion"""
        response = self.client.get(reverse('afficherObservations'))
        self.assertEqual(response.status_code, 302)
    
    def test_observations_list_user_sees_only_own(self):
        """Test qu'un utilisateur ne voit que ses propres observations"""
        self.client.login(username='user1', password='user123')
        response = self.client.get(reverse('afficherObservations'))
        self.assertEqual(response.status_code, 200)
        # Vérifier que l'observation de user1 est présente
        self.assertEqual(response.context['observations'].count(), 1)
        self.assertEqual(response.context['observations'].first().auteur, self.user1)
    
    def test_observations_list_admin_sees_all(self):
        """Test qu'un admin voit toutes les observations"""
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('afficherObservations'))
        self.assertEqual(response.status_code, 200)
        # Vérifier que l'admin voit toutes les observations
        self.assertEqual(response.context['observations'].count(), 2)
    
    def test_observation_detail_requires_login(self):
        """Test que le détail d'une observation nécessite une connexion"""
        response = self.client.get(reverse('afficherDetailsObservation', args=[self.observ_user1.id]))
        self.assertEqual(response.status_code, 302)
    
    def test_observation_detail_owner_can_access(self):
        """Test que le propriétaire peut accéder à son observation"""
        self.client.login(username='user1', password='user123')
        response = self.client.get(reverse('afficherDetailsObservation', args=[self.observ_user1.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Observation de user1')
    
    def test_observation_detail_other_user_forbidden(self):
        """Test qu'un autre utilisateur ne peut pas accéder à l'observation"""
        self.client.login(username='user2', password='user123')
        response = self.client.get(reverse('afficherDetailsObservation', args=[self.observ_user1.id]))
        self.assertEqual(response.status_code, 403)
    
    def test_observation_detail_admin_can_access(self):
        """Test qu'un admin peut accéder à toutes les observations"""
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('afficherDetailsObservation', args=[self.observ_user1.id]))
        self.assertEqual(response.status_code, 200)
    
    def test_new_observation_requires_login(self):
        """Test que la création d'observation nécessite une connexion"""
        response = self.client.get(reverse('newObservation'))
        self.assertEqual(response.status_code, 302)
    
    def test_new_observation_view(self):
        """Test de la vue de création d'observation"""
        self.client.login(username='user1', password='user123')
        response = self.client.get(reverse('newObservation'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'new_Observ.html')
    
    def test_new_observation_with_animal_param(self):
        """Test de création d'observation avec paramètre animal pré-rempli"""
        self.client.login(username='user1', password='user123')
        response = self.client.get(f"{reverse('newObservation')}?animal={self.animal.id}")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, str(self.animal.id))
    
    
    def test_edit_observation_requires_login(self):
        """Test que la modification nécessite une connexion"""
        response = self.client.get(reverse('editObservation', args=[self.observ_user1.id]))
        self.assertEqual(response.status_code, 302)
    
    def test_edit_observation_owner_can_edit(self):
        """Test que le propriétaire peut modifier son observation"""
        self.client.login(username='user1', password='user123')
        response = self.client.get(reverse('editObservation', args=[self.observ_user1.id]))
        self.assertEqual(response.status_code, 200)
    
    def test_edit_observation_other_user_forbidden(self):
        """Test qu'un autre utilisateur ne peut pas modifier"""
        self.client.login(username='user2', password='user123')
        response = self.client.get(reverse('editObservation', args=[self.observ_user1.id]))
        self.assertEqual(response.status_code, 403)
    
    def test_edit_observation_admin_can_edit(self):
        """Test qu'un admin peut modifier toute observation"""
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('editObservation', args=[self.observ_user1.id]))
        self.assertEqual(response.status_code, 200)
    
    def test_edit_observation_animal_field_disabled(self):
        """Test que le champ animal est désactivé lors de la modification"""
        self.client.login(username='user1', password='user123')
        response = self.client.get(reverse('editObservation', args=[self.observ_user1.id]))
        self.assertContains(response, 'disabled')
    
    def test_edit_observation_post(self):
        """Test de modification d'une observation"""
        self.client.login(username='user1', password='user123')
        data = {
            'animal': self.animal.id,
            'date': '2024-03-12T08:00',
            'latitude': '45.764043',
            'longitude': '4.835659',
            'description': 'Description modifiée'
        }
        response = self.client.post(reverse('editObservation', args=[self.observ_user1.id]), data)
        self.observ_user1.refresh_from_db()
        self.assertEqual(self.observ_user1.description, 'Description modifiée')
    
    def test_delete_observation_requires_login(self):
        """Test que la suppression nécessite une connexion"""
        response = self.client.get(reverse('deleteObservation', args=[self.observ_user1.id]))
        self.assertEqual(response.status_code, 302)
    
    def test_delete_observation_owner_can_delete(self):
        """Test que le propriétaire peut supprimer"""
        self.client.login(username='user1', password='user123')
        response = self.client.get(reverse('deleteObservation', args=[self.observ_user1.id]))
        self.assertEqual(response.status_code, 200)
    
    def test_delete_observation_other_user_forbidden(self):
        """Test qu'un autre utilisateur ne peut pas supprimer"""
        self.client.login(username='user2', password='user123')
        response = self.client.get(reverse('deleteObservation', args=[self.observ_user1.id]))
        self.assertEqual(response.status_code, 403)
    
    def test_delete_observation_admin_can_delete(self):
        """Test qu'un admin peut supprimer toute observation"""
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('deleteObservation', args=[self.observ_user1.id]))
        self.assertEqual(response.status_code, 200)
    


class AuthenticationViewsTest(TestCase):
    """Tests d'intégration pour l'authentification"""
    
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
    
    def test_signup_view_get(self):
        """Test de l'affichage du formulaire d'inscription"""
        response = self.client.get(reverse('signup'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'signup.html')
    
    def test_signup_view_post_regular_user(self):
        """Test de création d'un utilisateur régulier"""
        data = {
            'username': 'newuser',
            'password1': 'testpass123!',
            'password2': 'testpass123!',
            'est_admin': False
        }
        response = self.client.post(reverse('signup'), data)
        self.assertTrue(User.objects.filter(username='newuser').exists())
        new_user = User.objects.get(username='newuser')
        self.assertFalse(new_user.is_superuser)
        self.assertRedirects(response, reverse('animal_list'))
    
    def test_signup_view_post_admin_user(self):
        """Test de création d'un utilisateur admin"""
        data = {
            'username': 'adminuser',
            'password1': 'testpass123!',
            'password2': 'testpass123!',
            'est_admin': True
        }
        response = self.client.post(reverse('signup'), data)
        self.assertTrue(User.objects.filter(username='adminuser').exists())
        new_user = User.objects.get(username='adminuser')
        self.assertTrue(new_user.is_superuser)
        self.assertTrue(new_user.is_staff)
    
    def test_login_view(self):
        """Test de connexion"""
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'login.html')
    
    def test_login_post_valid(self):
        """Test de connexion avec identifiants valides"""
        data = {
            'username': 'testuser',
            'password': 'testpass123'
        }
        response = self.client.post(reverse('login'), data)
        self.assertTrue(response.wsgi_request.user.is_authenticated)
    
    def test_login_post_invalid(self):
        """Test de connexion avec identifiants invalides"""
        data = {
            'username': 'testuser',
            'password': 'wrongpassword'
        }
        response = self.client.post(reverse('login'), data)
        self.assertFalse(response.wsgi_request.user.is_authenticated)



class PermissionsTest(TestCase):
    """Tests des permissions et autorisations"""
    
    def setUp(self):
        self.client = Client()
        self.admin = User.objects.create_superuser(
            username='admin',
            password='admin123'
        )
        self.user = User.objects.create_user(
            username='user',
            password='user123'
        )
        self.animal = Animal.objects.create(
            nom_commun="Test",
            nom_savant="Test",
            embranchement="Test",
            classe="Test",
            ordre="Test",
            famille="Test",
            genre="Test",
            statut_conservation="LC",
            description="Test"
        )
    
    def test_anonymous_can_view_animals(self):
        """Test qu'un utilisateur anonyme peut voir les animaux"""
        response = self.client.get(reverse('animal_list'))
        self.assertEqual(response.status_code, 200)
        
        response = self.client.get(reverse('animal', args=[self.animal.id]))
        self.assertEqual(response.status_code, 200)
    
    def test_anonymous_cannot_view_observations(self):
        """Test qu'un utilisateur anonyme ne peut pas voir les observations"""
        response = self.client.get(reverse('afficherObservations'))
        self.assertEqual(response.status_code, 302)  # Redirect to login
    
    def test_regular_user_cannot_manage_animals(self):
        """Test qu'un utilisateur régulier ne peut pas gérer les animaux"""
        self.client.login(username='user', password='user123')
        
        # Tentative d'ajout
        response = self.client.get(reverse('newAnimal'))
        self.assertEqual(response.status_code, 302)
        
        # Tentative de modification
        response = self.client.get(reverse('editAnimal', args=[self.animal.id]))
        self.assertEqual(response.status_code, 302)
        
        # Tentative de suppression
        response = self.client.get(reverse('deleteAnimal', args=[self.animal.id]))
        self.assertEqual(response.status_code, 302)
    
    def test_admin_can_manage_animals(self):
        """Test qu'un admin peut gérer les animaux"""
        self.client.login(username='admin', password='admin123')
        
        response = self.client.get(reverse('newAnimal'))
        self.assertEqual(response.status_code, 200)
        
        response = self.client.get(reverse('editAnimal', args=[self.animal.id]))
        self.assertEqual(response.status_code, 200)
        
        response = self.client.get(reverse('deleteAnimal', args=[self.animal.id]))
        self.assertEqual(response.status_code, 200)


class IntegrationTest(TestCase):
    """Tests d'intégration complets - scénarios utilisateur"""
    
    def setUp(self):
        self.client = Client()
        self.admin = User.objects.create_superuser(
            username='admin',
            password='admin123'
        )
        self.user = User.objects.create_user(
            username='observer',
            password='observe123'
        )
    
    def test_complete_observation_workflow(self):
        """Test du workflow complet d'observation"""
        # 1. Admin crée un animal
        self.client.login(username='admin', password='admin123')
        animal_data = {
            'nom_commun': 'Aigle royal',
            'nom_savant': 'Aquila chrysaetos',
            'embranchement': 'Chordata',
            'classe': 'Aves',
            'ordre': 'Accipitriformes',
            'famille': 'Accipitridae',
            'genre': 'Aquila',
            'statut_conservation': 'LC',
            'description': 'Grand rapace diurne'
        }
        response = self.client.post(reverse('newAnimal'), animal_data)
        animal = Animal.objects.get(nom_commun='Aigle royal')
        
        # 2. Utilisateur se connecte
        self.client.login(username='observer', password='observe123')
        
        # 3. Utilisateur consulte la liste des animaux
        response = self.client.get(reverse('animal_list'))
        self.assertContains(response, 'Aigle royal')
        
        # 4. Utilisateur crée une observation
        observ_data = {
            'animal': animal.id,
            'date': '2024-06-10T11:45',
            'latitude': '45.923400',
            'longitude': '6.869000',
            'description': 'Posé sur un promontoire rocheux'
        }
        response = self.client.post(reverse('newObservation'), observ_data)
        observ = Observ.objects.get(animal=animal)
        self.assertEqual(observ.auteur, self.user)
        
        # 5. Utilisateur consulte ses observations
        response = self.client.get(reverse('afficherObservations'))
        self.assertContains(response, 'Aigle royal')
        
        # 6. Utilisateur modifie son observation
        observ_data['description'] = 'Description modifiée'
        response = self.client.post(reverse('editObservation', args=[observ.id]), observ_data)
        observ.refresh_from_db()
        self.assertEqual(observ.description, 'Description modifiée')
        
        # 7. Admin peut voir l'observation de l'utilisateur
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('afficherObservations'))
        self.assertContains(response, 'Aigle royal')
    
    def test_user_isolation(self):
        """Test de l'isolation des observations entre utilisateurs"""
        # Créer un animal
        animal = Animal.objects.create(
            nom_commun="Test Animal",
            nom_savant="Test",
            embranchement="Test",
            classe="Test",
            ordre="Test",
            famille="Test",
            genre="Test",
            statut_conservation="LC",
            description="Test"
        )
        
        # User1 crée une observation
        self.client.login(username='observer', password='observe123')
        observ_data = {
            'animal': animal.id,
            'date': '2024-01-01T12:00',
            'latitude': '45.0',
            'longitude': '4.0',
            'description': 'Observation user1'
        }
        self.client.post(reverse('newObservation'), observ_data)
        observ = Observ.objects.get(description='Observation user1')
        
        # User2 se connecte
        user2 = User.objects.create_user(username='observer2', password='observe123')
        self.client.login(username='observer2', password='observe123')
        
        # User2 ne peut pas voir l'observation de User1
        response = self.client.get(reverse('afficherObservations'))
        self.assertEqual(response.context['observations'].count(), 0)
        
        # User2 ne peut pas accéder au détail de l'observation de User1
        response = self.client.get(reverse('afficherDetailsObservation', args=[observ.id]))
        self.assertEqual(response.status_code, 403)
        
        # User2 ne peut pas modifier l'observation de User1
        response = self.client.get(reverse('editObservation', args=[observ.id]))
        self.assertEqual(response.status_code, 403)
        
        # User2 ne peut pas supprimer l'observation de User1
        response = self.client.get(reverse('deleteObservation', args=[observ.id]))
        self.assertEqual(response.status_code, 403)


class FixturesTest(TestCase):
    """Tests de chargement des fixtures"""
    
    fixtures = ['animals.json', 'observations.json', 'users.json']
    
    def test_animals_fixture_loaded(self):
        """Test que les fixtures animaux sont chargées"""
        self.assertEqual(Animal.objects.count(), 10)
        renard = Animal.objects.get(nom_commun="Renard roux")
        self.assertEqual(renard.nom_savant, "Vulpes vulpes")
        self.assertEqual(renard.statut_conservation, "LC")
    
    def test_observations_fixture_loaded(self):
        """Test que les fixtures observations sont chargées"""
        self.assertEqual(Observ.objects.count(), 50)
        first_observ = Observ.objects.get(pk=1)
        self.assertEqual(first_observ.animal.nom_commun, "Renard roux")
    
    def test_users_fixture_loaded(self):
        """Test que les fixtures utilisateurs sont chargées"""
        self.assertTrue(User.objects.filter(username='admin').exists())
        admin = User.objects.get(username='admin')
        self.assertTrue(admin.is_superuser)


class URLRoutingTest(TestCase):
    """Tests du routage des URLs"""
    
    
    def test_all_urls_resolve(self):
        """Test que toutes les URLs sont résolvables"""
        urls_to_test = [
            ('about', []),
            ('animal_list', []),
            ('animal', [1]),
            ('newAnimal', []),
            ('editAnimal', [1]),
            ('deleteAnimal', [1]),
            ('afficherObservations', []),
            ('afficherDetailsObservation', [1]),
            ('newObservation', []),
            ('editObservation', [1]),
            ('deleteObservation', [1]),
            ('signup', []),
            ('login', []),
            ('logout', []),
        ]
        
        for url_name, args in urls_to_test:
            url = reverse(url_name, args=args)
            self.assertIsNotNone(url)