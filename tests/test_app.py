"""
このテストモジュールでは、Flaskアプリケーションのホームページとヘルスチェックエンドポイントのテストを行います。
カバレッジ90%以上を目標として、正常系・異常系・エッジケースを網羅します。
"""
import pytest
from app import create_app
from flask import Flask
from flask.testing import FlaskClient


@pytest.fixture
def app() -> Flask:
    """
    テスト用の Flask アプリケーションを作成するフィクスチャ。
    各テストはこのフィクスチャを使用して独立した状態でテストを実行します。
    """
    app = create_app()
    app.config["TESTING"] = True
    return app


@pytest.fixture
def client(app: Flask) -> FlaskClient:
    """
    テスト用のクライアントを作成するフィクスチャ。
    HTTP リクエストの送受信に使用します。
    """
    return app.test_client()


class TestHomePage:
    """ホームページエンドポイントのテストクラス"""

    def test_home_page_returns_200(self, client: FlaskClient) -> None:
        """
        ホームページが正しく表示されることをテストする。
        正常系: GET リクエストでステータスコード200が返される。
        """
        # Act: ホームページにアクセス
        response = client.get("/")

        # Assert: ステータスコードが200であることを確認
        assert response.status_code == 200

    def test_home_page_contains_title(self, client: FlaskClient) -> None:
        """
        ホームページが正しいタイトルを含むことをテストする。
        期待される内容: 'Flask Container Ready' というテキストが存在する。
        """
        # Act: ホームページにアクセス
        response = client.get("/")

        # Assert: 期待されるテキストが含まれていることを確認
        assert "Flask Container Ready" in response.get_data(as_text=True)

    def test_home_page_content_type(self, client: FlaskClient) -> None:
        """
        ホームページのコンテンツタイプが HTML であることをテストする。
        期待値: Content-Type に 'text/html' が含まれる。
        """
        # Act: ホームページにアクセス
        response = client.get("/")

        # Assert: コンテンツタイプが HTML であることを確認
        assert "text/html" in response.content_type

    def test_home_page_post_method_not_allowed(self, client: FlaskClient) -> None:
        """
        ホームページに対して POST リクエストが拒否されることをテストする。
        異常系: POST メソッドはホームページでサポートされていない。
        """
        # Act: POST リクエストを送信
        response = client.post("/")

        # Assert: ステータスコード405（Method Not Allowed）が返される
        assert response.status_code == 405


class TestHealthCheckEndpoint:
    """ヘルスチェックエンドポイントのテストクラス"""

    def test_health_check_returns_200(self, client: FlaskClient) -> None:
        """
        ヘルスチェックエンドポイントが正常に応答することをテストする。
        正常系: GET リクエストでステータスコード200が返される。
        """
        # Act: ヘルスチェックエンドポイントにアクセス
        response = client.get("/health")

        # Assert: ステータスコードが200であることを確認
        assert response.status_code == 200

    def test_health_check_returns_json(self, client: FlaskClient) -> None:
        """
        ヘルスチェックエンドポイントが JSON 形式で応答することをテストする。
        期待値: Content-Type に 'application/json' が含まれる。
        """
        # Act: ヘルスチェックエンドポイントにアクセス
        response = client.get("/health")

        # Assert: コンテンツタイプが JSON であることを確認
        assert "application/json" in response.content_type

    def test_health_check_returns_ok_status(self, client: FlaskClient) -> None:
        """
        ヘルスチェックエンドポイントが 'ok' ステータスを返すことをテストする。
        期待値: {"status": "ok"} という JSON が返される。
        """
        # Act: ヘルスチェックエンドポイントにアクセス
        response = client.get("/health")

        # Assert: JSON の内容を検証
        assert response.get_json() == {"status": "ok"}

    def test_health_check_json_has_status_key(self, client: FlaskClient) -> None:
        """
        ヘルスチェック応答が 'status' キーを持つことをテストする。
        期待値: JSON オブジェクトに 'status' キーが存在する。
        """
        # Act: ヘルスチェックエンドポイントにアクセス
        response = client.get("/health")

        # Assert: 'status' キーが存在することを確認
        data = response.get_json()
        assert "status" in data

    def test_health_check_status_value(self, client: FlaskClient) -> None:
        """
        ヘルスチェック応答の 'status' の値が 'ok' であることをテストする。
        期待値: status の値が 'ok' という文字列である。
        """
        # Act: ヘルスチェックエンドポイントにアクセス
        response = client.get("/health")

        # Assert: status の値を検証
        data = response.get_json()
        assert data["status"] == "ok"

    def test_health_check_post_method_not_allowed(self, client: FlaskClient) -> None:
        """
        ヘルスチェックエンドポイントに対して POST リクエストが拒否されることをテストする。
        異常系: POST メソッドはヘルスチェックエンドポイントでサポートされていない。
        """
        # Act: POST リクエストを送信
        response = client.post("/health")

        # Assert: ステータスコード405（Method Not Allowed）が返される
        assert response.status_code == 405


class TestNotFoundRoutes:
    """存在しないエンドポイントのテストクラス"""

    def test_nonexistent_route_returns_404(self, client: FlaskClient) -> None:
        """
        存在しないパスへのアクセスが 404 を返すことをテストする。
        エッジケース: 定義されていないルートへのリクエスト。
        """
        # Act: 存在しないルートにアクセス
        response = client.get("/nonexistent")

        # Assert: ステータスコード404が返される
        assert response.status_code == 404

    def test_invalid_path_returns_404(self, client: FlaskClient) -> None:
        """
        無効なパスへのアクセスが 404 を返すことをテストする。
        エッジケース: ランダムなパスへのリクエスト。
        """
        # Act: 無効なパスにアクセス
        response = client.get("/api/invalid/path")

        # Assert: ステータスコード404が返される
        assert response.status_code == 404


class TestAppFactory:
    """アプリケーションファクトリ関数のテストクラス"""

    def test_create_app_returns_flask_instance(self) -> None:
        """
        create_app() が Flask インスタンスを返すことをテストする。
        期待値: 返り値が Flask クラスのインスタンスである。
        """
        # Act: create_app を呼び出し
        app = create_app()

        # Assert: 返り値が Flask インスタンスであることを確認
        assert isinstance(app, Flask)

    def test_create_app_multiple_instances_are_independent(self) -> None:
        """
        複数回の create_app() 呼び出しが独立したインスタンスを返すことをテストする。
        期待値: 各インスタンスは異なるオブジェクトである。
        """
        # Act: create_app を2回呼び出し
        app1 = create_app()
        app2 = create_app()

        # Assert: 異なるインスタンスであることを確認
        assert app1 is not app2

    def test_create_app_has_required_routes(self) -> None:
        """
        create_app() が必要なルートを持つことをテストする。
        期待値: '/' と '/health' ルートが登録されている。
        """
        # Act: アプリケーションを作成
        app = create_app()

        # Assert: 必要なルートが存在することを確認
        routes = [str(rule) for rule in app.url_map.iter_rules()]
        assert "/" in routes
        assert "/health" in routes
