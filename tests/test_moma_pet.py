"""
MomaPet Test Suite
"""
import pytest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from moma_pet import MomaPetAI


class TestMomaPetAI:
    """Test MomaPetAI class"""
    
    @pytest.fixture
    def pet(self):
        """Create a test pet instance"""
        return MomaPetAI(pet_name="TestPet", pet_type="dog")
    
    def test_initialization(self, pet):
        """Test pet initialization"""
        assert pet.pet_name == "TestPet"
        assert pet.pet_type == "dog"
        assert pet.activities == []
    
    def test_simulate_detection(self, pet):
        """Test pet detection simulation"""
        detection = pet.simulate_detection()
        
        assert "activity" in detection
        assert "sound" in detection
        assert "mood" in detection
        assert "timestamp" in detection
    
    def test_activity_types(self, pet):
        """Test that detected activities are valid"""
        for _ in range(10):
            detection = pet.simulate_detection()
            activity = detection["activity"]
            
            # Activity should be a string
            assert isinstance(activity, str)
            # Activity should not be empty
            assert len(activity) > 0
    
    def test_sound_types(self, pet):
        """Test that detected sounds are valid"""
        for _ in range(10):
            detection = pet.simulate_detection()
            sound = detection["sound"]
            
            # Sound should be a string
            assert isinstance(sound, str)
            # Sound should not be empty
            assert len(sound) > 0
    
    def test_mood_types(self, pet):
        """Test that detected moods are valid"""
        valid_moods = ['开心', '平静', '警觉', '好奇', '慵懒']
        
        for _ in range(10):
            detection = pet.simulate_detection()
            mood = detection["mood"]
            
            # Mood should be in valid list
            assert mood in valid_moods
    
    def test_activity_storage(self, pet):
        """Test that activities are stored"""
        initial_count = len(pet.activities)
        
        detection = pet.simulate_detection()
        pet.activities.append(detection["activity"])
        
        assert len(pet.activities) == initial_count + 1
    
    def test_cat_detection(self):
        """Test cat-specific detection"""
        cat = MomaPetAI(pet_name="Whiskers", pet_type="cat")
        detection = cat.simulate_detection()
        
        # Cat activities should be cat-specific
        cat_activities = ['睡觉中', '在梳理毛发', '盯着移动物体', '在窗台晒太阳', '在玩耍', '在吃饭', '喵喵叫', '在伸懒腰']
        assert detection["activity"] in cat_activities
    
    def test_dog_detection(self):
        """Test dog-specific detection"""
        dog = MomaPetAI(pet_name="Buddy", pet_type="dog")
        detection = dog.simulate_detection()
        
        # Dog activities should be dog-specific
        dog_activities = ['睡觉中', '正在吃饭', '在玩耍', '盯着窗外', '跑来跑去', '摇尾巴', '在喝水', '在门口等你']
        assert detection["activity"] in dog_activities


class TestPetTypes:
    """Test different pet types"""
    
    @pytest.mark.parametrize("pet_type", ["dog", "cat", "rabbit", "bird", "hamster"])
    def test_pet_type_initialization(self, pet_type):
        """Test initialization with different pet types"""
        pet = MomaPetAI(pet_name="TestPet", pet_type=pet_type)
        assert pet.pet_type == pet_type


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
