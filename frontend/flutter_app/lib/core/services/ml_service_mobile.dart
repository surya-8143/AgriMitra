import 'package:flutter/foundation.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:image_picker/image_picker.dart';

import '../api/api_client.dart';
import '../api/diagnosis_api.dart';

/// Mobile ML service uses backend inference only.
class MLService {
  final Ref ref;

  MLService(this.ref);

  Future<void> initialize() async {
    // Backend-only mode: no local TFLite interpreter initialization.
    debugPrint('MLService (Mobile): backend-only mode initialized');
  }

  Future<Map<String, dynamic>> predict(XFile imageFile) async {
    try {
      return await requestDiagnosis(ref.read(apiClientProvider), imageFile);
    } catch (e) {
      debugPrint('MLService (Mobile): Prediction failed - $e');
      rethrow;
    }
  }

  void dispose() {}
}
