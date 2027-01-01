import 'package:flutter/foundation.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:image_picker/image_picker.dart';

import '../api/api_client.dart';
import '../api/diagnosis_api.dart';

/// Web ML service. TFLite cannot run in a browser, so the backend model makes
/// every prediction.
class MLService {
  final Ref ref;

  MLService(this.ref);

  Future<void> initialize() async {
    debugPrint('MLService (Web): using the backend model');
  }

  Future<Map<String, dynamic>> predict(XFile imageFile) async {
    try {
      return await requestDiagnosis(ref.read(apiClientProvider), imageFile);
    } catch (e) {
      debugPrint('MLService (Web): Prediction failed - $e');
      rethrow;
    }
  }

  void dispose() {}
}
