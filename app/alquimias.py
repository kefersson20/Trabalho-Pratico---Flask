
from app import db
from app.models.models import User, Post
from werkzeug.security import generate_password_hash, check_password_hash


# ==========================================
# 1. VALIDAR USUÁRIO E SENHA
# ==========================================

def validate_user_password(username, password):
    user = User.query.filter_by(username=username).first()

    if user:
        # Verifica senhas que já estão protegidas por hash
        try:
            if check_password_hash(user.password, password):
                return user
        except (ValueError, TypeError):
            pass

        # Compatibilidade com senhas antigas em texto puro
        if user.password == password:
            user.password = generate_password_hash(password)
            db.session.commit()
            return user

    return None


# ==========================================
# 2. VERIFICAR SE O USUÁRIO JÁ EXISTE
# ==========================================

def user_exists(username):
    user = User.query.filter_by(username=username).first()

    if user:
        return True

    return False


# ==========================================
# 3. CRIAR NOVO USUÁRIO
# ==========================================

def create_user(username, password, photo_url, bio):
    user = User(
        username=username,
        password=generate_password_hash(password),
        photo_url=photo_url,
        bio=bio
    )

    db.session.add(user)
    db.session.commit()

    return user


# ==========================================
# 4. CRIAR PUBLICAÇÃO
# ==========================================

def create_post(body, user):
    post = Post(
        body=body,
        author=user
    )

    db.session.add(post)
    db.session.commit()

    return post


# ==========================================
# 5. BUSCAR LINHA DO TEMPO
# ==========================================

def get_timeline():
    return Post.query.order_by(
        Post.timestamp.desc()
    ).limit(5).all()

# ==========================================
# 6. ATUALIZAR PERFIL DO USUÁRIO
# ==========================================

def update_user_profile(user, photo_url, bio):
    user.photo_url = photo_url
    user.bio = bio

    db.session.commit()

    return user
