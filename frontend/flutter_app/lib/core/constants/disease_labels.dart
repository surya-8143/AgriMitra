/// Parse label to extract plant name and disease
class DiseaseInfo {
  final String plant;
  final String disease;
  final bool isHealthy;

  DiseaseInfo({required this.plant, required this.disease, required this.isHealthy});

  /// Parse a label like 'apple_black_rot' or 'healthy_apple'
  factory DiseaseInfo.fromLabel(String label) {
    final parts = label.split('_');
    
    if (parts.isNotEmpty && parts[0] == 'healthy') {
      // Format: healthy_plantname
      final plant = parts.sublist(1).join(' ');
      return DiseaseInfo(
        plant: _capitalize(plant),
        disease: 'Healthy',
        isHealthy: true,
      );
    } else if (parts.isNotEmpty && parts[0] == 'diseased') {
      // Format: diseased_plantname
      final plant = parts.sublist(1).join(' ');
      return DiseaseInfo(
        plant: _capitalize(plant),
        disease: 'Diseased (Unknown)',
        isHealthy: false,
      );
    } else if (parts.length >= 2) {
      // Format: plant_disease_name
      final plant = parts[0];
      final disease = parts.sublist(1).join(' ');
      return DiseaseInfo(
        plant: _capitalize(plant),
        disease: _capitalize(disease),
        isHealthy: false,
      );
    }
    
    return DiseaseInfo(plant: 'Unknown', disease: label, isHealthy: false);
  }

  static String _capitalize(String s) {
    if (s.isEmpty) return s;
    return s.split(' ').map((word) {
      if (word.isEmpty) return word;
      return word[0].toUpperCase() + word.substring(1);
    }).join(' ');
  }
}
