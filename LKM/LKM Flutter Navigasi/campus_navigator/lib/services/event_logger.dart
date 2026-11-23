/// Global Event Logger Service (Praktik 7 - Challenge E)
class EventLogger {
  static final List<String> logs = [];

  static void log(String eventDescription) {
    final timestamp = DateTime.now().toIso8601String().substring(11, 19);
    logs.insert(0, '[$timestamp] $eventDescription');
    if (logs.length > 5) {
      logs.removeLast();
    }
  }
}
