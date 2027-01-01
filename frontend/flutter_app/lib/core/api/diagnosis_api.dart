import 'package:image_picker/image_picker.dart';

import '../constants/disease_labels.dart';
import 'api_client.dart';
import 'api_config.dart';

/// The server answered, but not with a diagnosis. [message] is shown to the user.
class DiagnosisException implements Exception {
  final String message;

  const DiagnosisException(this.message);

  @override
  String toString() => message;
}

/// Uploads [imageFile] to the backend model and returns its diagnosis.
///
/// The web and mobile ML services both use this, so neither can show a result
/// that the backend did not produce. Every failure throws.
Future<Map<String, dynamic>> requestDiagnosis(
  ApiClient api,
  XFile imageFile,
) async {
  // Browsers report the file type, which a name such as `leaf.jfif` does not
  // reveal, or an empty string when they do not know it.
  final type = imageFile.mimeType;
  final response = await api.uploadFileBytes(
    ApiConfig.predict,
    bytes: await imageFile.readAsBytes(),
    filename: imageFile.name,
    mimeType: type == null || type.isEmpty ? null : type,
    fieldName: 'file',
  );

  final data = response.data;
  if (data is! Map<String, dynamic> ||
      data['disease'] is! String ||
      data['disease_id'] is! String ||
      data['confidence'] is! num) {
    throw const DiagnosisException(
      'The server did not return a diagnosis. Please try again.',
    );
  }
  return normalizeDiagnosis(data);
}

/// Adds the fields the screens read but the backend only implies.
///
/// The plant, and whether it is healthy, are part of `disease_id` (for example
/// `healthy_tomato`). The backend calls a healthy plant "mild", so its severity
/// becomes "none" here.
Map<String, dynamic> normalizeDiagnosis(Map<String, dynamic> diagnosis) {
  final label = diagnosis['disease_id'];
  if (label is! String || label.isEmpty) return diagnosis;

  final info = DiseaseInfo.fromLabel(label);
  return {
    ...diagnosis,
    'plant': info.plant,
    'is_healthy': info.isHealthy,
    if (info.isHealthy) 'severity': 'none',
  };
}
