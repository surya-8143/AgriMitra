import 'dart:convert';
import 'package:http/http.dart' as http;

import '../../../core/api/api_config.dart';
import '../../../core/storage/secure_storage.dart';

/// Farm assistant client. Calls the backend's /assistant/chat proxy so the
/// Gemini API key never ships inside the app.
class GeminiService {
  static const String _chatPath = '/assistant/chat';

  /// Sends a prompt to the assistant and returns the generated text.
  /// [language]: The target language for the response (default: 'English').
  Future<String> getAIResponse(String prompt, {String language = 'English'}) async {
    try {
      final token = await SecureStorage.getAccessToken();
      final response = await http.post(
        Uri.parse('${ApiConfig.baseUrl}$_chatPath'),
        headers: {
          'Content-Type': 'application/json',
          if (token != null) 'Authorization': 'Bearer $token',
        },
        body: jsonEncode({'prompt': prompt, 'language': language}),
      );

      if (response.statusCode == 200) {
        final data = jsonDecode(utf8.decode(response.bodyBytes));
        return (data['reply'] as String?) ?? 'No response from the assistant.';
      }
      if (response.statusCode == 401) {
        return 'Error: please sign in again to use the assistant.';
      }
      return 'Error: ${response.statusCode} - ${response.reasonPhrase}';
    } catch (e) {
      return 'Exception: $e';
    }
  }

  /// Refines the raw output from the ML model into a user-friendly diagnosis.
  /// [rawDiseaseName]: The label predicted by the ML model (e.g., "Tomato___Target_Spot").
  /// [confidence]: The probability score (0.0 to 1.0).
  Future<String> explainDiseaseDiagnosis(String rawDiseaseName, double confidence, {String language = 'English'}) async {
    final prompt = "A crop disease detection model identified '$rawDiseaseName' with ${(confidence * 100).toStringAsFixed(1)}% confidence. "
        "Please explain what this disease is, its symptoms, and provide 3 practical treatment steps for a farmer. "
        "Keep the language simple and encouraging.";
    
    return await getAIResponse(prompt, language: language);
  }
}
