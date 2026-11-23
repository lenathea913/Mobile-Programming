import 'package:flutter_test/flutter_test.dart';
import 'package:campus_navigator/main.dart';

void main() {
  testWidgets('CampusNavigatorApp smoke test', (WidgetTester tester) async {
    // Build our app and trigger a frame.
    await tester.pumpWidget(const CampusNavigatorApp());

    // Verify that Campus Navigator title exists.
    expect(find.text('Campus Navigator'), findsOneWidget);
  });
}
